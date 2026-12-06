#!/usr/bin/env python3
"""Curate sonosamples from VSCO 2 CE and VCSL (both CC0 1.0).

usage: curate.py SONOMORPH_CHECKOUT VSCO_CHECKOUT VCSL_CHECKOUT

Reuses Sonomorph's library/samples/curate.py (trim, loop, tune, level,
FLAC) and adds the instruments listed below. Writes samples/ and its
.sfz maps next to this file. Do not edit the output: rerun this.
"""
import glob, importlib.util, os, re, sys, wave

import numpy as np

VCSL_COMMIT = "see README.md"
SKIP = set()
DYN = {"ppp": 1, "pp": 2, "p": 3, "mp": 4, "mf": 5, "f": 6, "ff": 7, "fff": 8}


def load_curate(sonomorph):
    spec = importlib.util.spec_from_file_location("curate", os.path.join(sonomorph, "library/samples/curate.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    base = m.layer_rr

    def layer_rr(fn):  # also _vl2 and dynamics words (_pp_, _f_)
        v = re.search(r"_vl(\d+)", fn)
        d = re.search(r"_(ppp|pp|p|mp|mf|f|ff|fff)(?:_|\.)", fn)
        rr = re.search(r"_rr(\d+)", fn, re.I)
        if v or d:
            return (int(v.group(1)) if v else DYN[d.group(1)]), (int(rr.group(1)) if rr else 1)
        return base(fn)
    m.layer_rr = layer_rr
    notes = m.NOTES

    def name_midi(fn):  # also a leading note (C#3_mf_1.wav) and a bare MIDI number (Organ_37.wav)
        n = re.search(r"(?:^|_)([A-G]#?)(-?\d)(?:_|\.)", fn)
        if n:
            return 12 * (int(n.group(2)) + 2) + notes[n.group(1)]
        k = re.search(r"_(\d{2,3})(?:_rr\d+)?\.wav$", fn)
        if k and "_Man" in fn:  # organ files are numbered from an offset: Quiet 167 is A5 (81)
            return int(k.group(1)) - (86 if "Quiet" in fn else 0) + (35 if "Rode" in fn else 0)
        return int(k.group(1)) if k else None
    m.name_midi = name_midi
    yin = m.yin

    def safe_yin(x, fmin=25.0, fmax=2500.0):  # a minimum at the last lag reads past the end
        try:
            return yin(x, fmin, fmax)
        except IndexError:
            return yin(x, fmin * 1.25, fmax)
    m.yin = safe_yin

    def load(path):  # some VCSL files are 48 kHz: resample them in the frequency domain
        w = wave.open(path)
        n, sw, ch, sr = w.getnframes(), w.getsampwidth(), w.getnchannels(), w.getframerate()
        raw = w.readframes(n)
        if sw == 2:
            x = np.frombuffer(raw, "<i2").astype(np.float64) / 32768
        else:
            b = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(np.int32)
            x = b[:, 0] | (b[:, 1] << 8) | (b[:, 2] << 16)
            x = np.where(x >= 1 << 23, x - (1 << 24), x).astype(np.float64) / 8388608
        x = x.reshape(-1, ch).mean(axis=1)
        if sr != m.RATE:
            k = round(len(x) * m.RATE / sr)
            x = np.fft.irfft(np.fft.rfft(x)[: k // 2 + 1], k) * (k / len(x))
        return x
    m.load = load
    return m


# name: (source, glob, kind, layers, longest seconds, family)
PITCHED = {
    # woodwinds (VSCO 2 CE)
    "flute_sus": ("vsco", "Woodwinds/Flute/susvib/*.wav", "sustain", 1, 3.2, "woodwinds"),
    "flute_stac": ("vsco", "Woodwinds/Flute/stac/*.wav", "short", 1, 0.8, "woodwinds"),
    "piccolo_sus": ("vsco", "Woodwinds/Piccolo/Sus/*.wav", "sustain", 1, 3.2, "woodwinds"),
    "oboe_sus": ("vsco", "Woodwinds/Oboe/Vib/*.wav", "sustain", 1, 3.2, "woodwinds"),
    "clarinet_sus": ("vsco", "Woodwinds/Clarinet/susLong/*.wav", "sustain", 1, 3.2, "woodwinds"),
    "clarinet_stac": ("vsco", "Woodwinds/Clarinet/stac/*.wav", "short", 1, 0.8, "woodwinds"),
    "bassoon_sus": ("vsco", "Woodwinds/Bassoon/sus/*.wav", "sustain", 1, 3.2, "woodwinds"),
    "bassoon_stac": ("vsco", "Woodwinds/Bassoon/stac/*.wav", "short", 1, 0.8, "woodwinds"),
    # keys
    "piano": ("vcsl", "Chordophones/Zithers/Grand Piano, Kawai/Sustains/*.wav", "short", 2, 6.0, "keys"),
    "piano_upright": ("vsco", "Keys/Upright Nr1/*.wav", "short", 1, 4.0, "keys"),
    "harpsichord": ("vcsl", "Chordophones/Zithers/Harpsichord, Flemish/Sustains/Low/*.wav", "short", 1, 3.0, "keys"),
    "organ": ("vsco", "Keys/Organ/Loud/*Man3Open_*.wav", "sustain", 1, 3.2, "keys"),
    "organ_soft": ("vsco", "Keys/Organ/Quiet/*Man*_*.wav", "sustain", 1, 3.2, "keys"),
    "fm_piano": ("vcsl", "Electrophones/TX81Z/FM Piano/*.wav", "short", 1, 3.0, "keys"),
    "fm_clav": ("vcsl", "Electrophones/TX81Z/Clavisynth/*.wav", "short", 1, 1.5, "keys"),
    # mallets and harp
    "harp": ("vsco", "Strings/Harp/*.wav", "short", 1, 4.0, "mallets"),
    "glockenspiel": ("vsco", "Percussion/Glock/*.wav", "short", 1, 3.0, "mallets"),
    "marimba": ("vsco", "Percussion/Marimba/*.wav", "short", 1, 2.0, "mallets"),
    "xylophone": ("vsco", "Percussion/Xylo/*.wav", "short", 1, 1.5, "mallets"),
    "vibraphone": ("vcsl", "Idiophones/Struck Idiophones/Vibraphone/Soft Mallets/*.wav", "short", 1, 4.0, "mallets"),
    "tubular_bells": ("vcsl", "Idiophones/Struck Idiophones/Tubular Bells 1/*.wav", "short", 1, 6.0, "mallets"),
    # soloists (VSCO 2 CE)
    "violin_solo_sus": ("vsco", "Strings/Solo Violin/Arco Vib/*.wav", "sustain", 1, 3.2, "strings"),
    "violin_solo_pizz": ("vsco", "Strings/Solo Violin/Pizz/*.wav", "short", 1, 1.2, "strings"),
    "violin_solo_trem": ("vsco", "Strings/Solo Violin/Trem/*.wav", "sustain", 1, 2.8, "strings"),
    "violas_pizz": ("vsco", "Strings/Viola Section/pizz/*.wav", "short", 1, 1.2, "strings"),
    "basses_pizz": ("vsco", "Strings/Solo Contrabass/Pizz/*.wav", "short", 1, 1.4, "strings"),
    "basses_trem": ("vsco", "Strings/Solo Contrabass/Trem/*.wav", "sustain", 1, 2.8, "strings"),
    "trumpet_muted": ("vsco", "Brass/Trumpet/straightM-sus/*.wav", "sustain", 1, 3.2, "brass"),
    "horn_muted": ("vsco", "Brass/F Horn/mute/*.wav", "sustain", 1, 3.2, "brass"),
    # reeds (VCSL)
    "sax_tenor": ("vcsl", "Aerophones/Reed Aerophones/Tenor Saxophone/Vibrato/*.wav", "sustain", 1, 3.2, "reeds"),
    "sax_tenor_stac": ("vcsl", "Aerophones/Reed Aerophones/Tenor Saxophone/Staccato/*.wav", "short", 1, 0.8, "reeds"),
    "saxello": ("vcsl", "Aerophones/Reed Aerophones/Saxello/Vibrato/*.wav", "sustain", 1, 3.2, "reeds"),
    # world (VCSL)
    "kalimba": ("vcsl", "Idiophones/Plucked Idiophones/Kalimba, Kenya/*.wav", "short", 1, 2.5, "world"),
    "mbira": ("vcsl", "Idiophones/Plucked Idiophones/Mbira dzaVadzimu*/*.wav", "short", 1, 3.0, "world"),
    "balafon": ("vcsl", "Idiophones/Struck Idiophones/Balafon/Soft Mallet/*.wav", "short", 1, 1.5, "world"),
    "dan_tranh": ("vcsl", "Chordophones/Zithers/Dan Tranh/Normal/*.wav", "short", 1, 3.0, "world"),
    "ocarina": ("vcsl", "Aerophones/Edge-blown Aerophones/Ocarina, Typical/Sustains/SusVib/*.wav", "sustain", 1, 3.2, "world"),
    "recorder": ("vcsl", "Aerophones/Edge-blown Aerophones/Baroque Alto Recorder/Sustain/*.wav", "sustain", 1, 3.2, "world"),
    "harmonica": ("vcsl", "Aerophones/Free Aerophones/Harmonica-Hohner-Special20-C/Sustains/Soft/*.wav", "sustain", 1, 3.2, "world"),
    "wine_glasses": ("vcsl", "Idiophones/Friction Idiophones/Wine Glasses/Sustains/Slow/*.wav", "sustain", 1, 3.2, "world"),
}

D = "Membranophones/Struck Membranophones/"
I = "Idiophones/Struck Idiophones/"
# unpitched maps: name -> [(GM key, glob (first match), lovel, hivel, longest)]
MAPS = {
    "drums": [
        (38, D + "Snare Drum, Modern 1/Snare2_HitNS_v2_rr1_Mid.wav", 1, 80, 1.2),
        (38, D + "Snare Drum, Modern 1/Snare2_HitNS_v5_rr1_Mid.wav", 81, 127, 1.2),
        (40, D + "Snare Drum, Modern 1/Snare2_HitSN_v3_rr1_Mid.wav", 1, 127, 1.2),
        (37, D + "Snare Drum, Modern 1/Snare2_stick_v*_rr1_Mid.wav", 1, 127, 0.6),
        (45, D + "Tom 1/Stick/TomH_HitS_v3_rr1_Mid.wav", 1, 127, 1.5),
        (47, D + "Tom 1/Mallet/TomH_HitM_v3_rr1_Mid.wav", 1, 127, 1.5),
        (42, I + "Hi-Hat Cymbal/HiHat_HitC_v3*_Mid.wav", 1, 127, 0.4),
        (44, I + "Hi-Hat Cymbal/HiHat_Close*_Mid.wav", 1, 127, 0.4),
        (46, I + "Hi-Hat Cymbal/HiHat_HitO_*Mid.wav", 1, 127, 1.5),
        (49, I + "Suspended Cymbal 1/susCymb1_cresc_1.5s.wav", 1, 127, 4.0),
        (51, I + "Suspended Cymbal 1/susCymb1_bow_7.wav", 1, 127, 3.0),
    ],
    "hand_percussion": [
        (63, D + "Conga/Conga_HitN_v3*_Sum.wav", 1, 127, 1.0),
        (62, D + "Conga/Conga_HitFM_v2_rr1_Sum.wav", 1, 127, 1.0),
        (64, D + "Conga/Tumba_HitN_v3*_Sum.wav", 1, 127, 1.0),
        (60, D + "Bongos/BongoH_Hit1_v3*_Mid.wav", 1, 127, 0.8),
        (61, D + "Bongos/BongoL_Hit1_v3*_Mid.wav", 1, 127, 0.8),
        (54, I + "Tambourine 1/Tamb1_Hit_v2_rr1_Mid.wav", 1, 127, 1.0),
        (70, I + "Shaker, Small/Mid_Shaker_Slap*.wav", 1, 127, 0.5),
        (75, I + "Claves/Claves1_Hit_v3*_Mid.wav", 1, 127, 0.4),
        (76, I + "Woodblock/wood_click_mp.wav", 1, 127, 0.4),
        (56, I + "Cowbells/Cowbell1_Normal_v3*_Mid.wav", 1, 127, 0.8),
        (81, I + "Triangles/Legacy/1/triangle1_hit_mp.wav", 1, 127, 3.0),
        (73, I + "Guiro/Guiro_Hit_rr1_Mid.wav", 1, 127, 1.0),
        (74, I + "Guiro/Guiro_Med_rr1_Mid.wav", 1, 127, 1.5),
        (83, I + "Sleigh Bells/Sleighbells_Hit_rr1_Mid.wav", 1, 127, 1.5),
        (84, I + "Mark Trees/Legacy/windchimes_desc1.wav", 1, 127, 3.0),
    ],
}


def first(src, pattern):
    hits = sorted(glob.glob(os.path.join(src, pattern), recursive=True))
    if not hits:
        raise SystemExit(f"no file for {pattern}")
    return hits[0]


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(2)
    c = load_curate(sys.argv[1])
    real_glob = glob.glob

    class G:  # the module's glob, minus the files left out
        @staticmethod
        def glob(p, **kw):
            return [f for f in real_glob(p, **kw) if f not in SKIP]
    c.glob = G
    src = {"vsco": sys.argv[2], "vcsl": sys.argv[3]}
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples")
    only = set(sys.argv[4:])
    total = 0
    for name, (s, pattern, kind, layers, longest, family) in PITCHED.items():
        if only and name not in only:
            continue
        c.SRC = src[s]
        while True:  # a file whose pitch disagrees with its name is left out, and said so
            try:
                total += c.curate_pitched(src[s], out, name, pattern, kind, layers, longest, family)
                break
            except (ValueError, IndexError) as e:  # nothing usable, or a file pitch tracking cannot read
                print(f"  EMPTY {name}: {e}")
                break
            except SystemExit as e:
                bad = str(e).split(": named MIDI")[0]
                if bad == str(e):
                    raise
                print(f"  skip {os.path.basename(bad)}: {str(e).split(': ', 1)[1]}")
                SKIP.add(bad)
    for name, entries in MAPS.items():
        if only and name not in only:
            continue
        c.SRC = src["vcsl"]
        samples = []
        for key, pattern, lo, hi, longest in entries:
            f = first(src["vcsl"], pattern)
            x = c.load(f)
            samples.append((c.cut_short(x[c.onset(x):], longest), f, key, 0, (lo, hi), None, None))
        total += c.finish(out, name, "percussion", samples, pitched=False)
    # the maps say where each sample came from
    for f in glob.glob(os.path.join(out, "*.sfz")):
        t = open(f).read().replace("curated from VSCO 2 CE (4403009), CC0 1.0, by audio/samples/curate.py",
                                   "curated from VSCO 2 CE (4403009) or VCSL, CC0 1.0, by sonosamples/curate.py")
        open(f, "w").write(t)
    print(f"total {total / 1e6:.1f} MB")

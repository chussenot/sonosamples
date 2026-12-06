# sonosamples

Sampled instrument palettes for [sonomorph](https://github.com/chussenot/sonomorph):
42 instruments in 9 palettes, curated from two CC0 libraries, and 15
recorded guitar cabinets. Kept out of
the engine repository so that its consumers do not download them unless
they want them. Audio is stored with Git LFS.

## Use

```bash
git lfs install
git clone https://github.com/chussenot/sonosamples
```

In a score, include sonomorph's `desk.inc` first, then a palette:

```
include @library/instruments/desk.inc
include /path/to/sonosamples/instruments/keys.inc

note 0 2 piano C4 100
```

## Palettes

| Palette | Instruments | Source |
|---|---|---|
| `keys.inc` | piano (Kawai grand, 2 layers), piano_upright, harpsichord, organ, organ_soft | VCSL, VSCO 2 CE |
| `mallets.inc` | harp, glockenspiel, marimba, xylophone, vibraphone, tubular_bells | VSCO 2 CE, VCSL |
| `woodwinds.inc` | flute, flute_stac, piccolo, oboe, clarinet, clarinet_stac, bassoon, bassoon_stac | VSCO 2 CE |
| `drums.inc` | ac_kick (synth), ac_kit on GM keys: snare 38, rim 37, snares-off 40, toms 45 47, hi-hats 42 44 46, cymbals 49 51 | VCSL |
| `hand_percussion.inc` | one GM key map: bongos, congas, tambourine, cowbell, shaker, guiro, claves, woodblock, triangle, sleigh bells, mark trees | VCSL |
| `soloists.inc` | violin_solo (arco, pizz, trem), violas_pizz, basses_pizz, basses_trem, trumpet_muted, horn_muted | VSCO 2 CE |
| `electric_keys.inc` | fm_piano, fm_clav (TX81Z) | VCSL |
| `reeds.inc` | sax_tenor, sax_tenor_stac, saxello | VCSL |
| `world.inc` | kalimba, mbira, balafon, dan_tranh, ocarina, recorder, harmonica, wine_glasses | VCSL |
| `guitar_cabinets.inc` | re-voices sonomorph's `guitars_amp` (power chord, palm mute) with a recorded 4x12; include after `guitars.inc` (needs a sonomorph newer than 0.4.1, which lets a bus be declared again). 15 cabinet impulse responses in `samples/cabinets/jester_brutal/` for `cab_ir=` | Jester's Brutal Pack |

Each palette declares its buses and sends to sonomorph's desk (`room`,
`hall`); levels were measured against the desk (peaks −15 to −5 dBFS
per note). No cajon: VCSL has none.

## Layout

- `instruments/*.inc`: the palettes; `sfz=` paths are relative to them.
- `samples/*.sfz`: one map per instrument; every `<region>` names the
  source file it came from.
- `samples/<family>/<name>/*.flac`: mono, trimmed, looped where they sustain.
- `samples/cabinets/<pack>/*.flac`: guitar cabinet impulse responses, cut
  to 8192 samples, for a bus's `cab_ir=`; `curate_cabinets.sh` rebuilds them.
- `curate.py`: rebuilds everything else. It reuses sonomorph's
  `library/samples/curate.py` and adds VCSL's naming, 48 kHz sources and
  a few fixes; do not edit the maps by hand, rerun it:

```bash
python3 curate.py SONOMORPH_CHECKOUT VSCO_CHECKOUT VCSL_CHECKOUT [names...]
```

## Sources and license

- [VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE),
  commit `440300901dfe9275fd84e0b7763af1f8443ae62e`, CC0 1.0.
- [Versilian Community Sample Library](https://github.com/sgossner/VCSL),
  commit `c1ea7bcc3c7309650ab0da9d15c9cd1fbc4a4c7e`, CC0 1.0.

- [Jester's Brutal Pack](https://www.jester-dyne-productions.com/brutal-ir-pack/)
  1.0 by Jester Dyne Productions, CC0 (stated in the pack's handbook).

Everything here is released under CC0 1.0 as well: see `LICENSE`.

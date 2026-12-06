#!/bin/sh
# Rebuilds samples/cabinets/jester_brutal/ from Jester's Brutal Pack
# (Jester Dyne Productions, CC0): the 48 kHz impulses, cut to their first
# 8192 samples (what sonomorph's cab_ir= convolves) with a 1024-sample
# fade-out over the end of that, written as 24-bit mono FLAC.
#
#   ./curate_cabinets.sh EXTRACTED_PACK_DIR
#
# EXTRACTED_PACK_DIR is the unzipped Jesters_Brutal_Pack_1.0 folder.
set -eu
src="$1/Impulses/48kHz"
out="$(dirname "$0")/samples/cabinets/jester_brutal"
mkdir -p "$out"
for f in "$src"/*.wav; do
    name=$(basename "$f" .wav | tr 'A-Z' 'a-z' | sed 's/^[0-9]*_//')
    ffmpeg -v error -y -i "$f" \
        -af "atrim=end_sample=8192,afade=t=out:start_sample=7168:nb_samples=1024" \
        -c:a flac -sample_fmt s32 -bits_per_raw_sample 24 "$out/$name.flac"
done

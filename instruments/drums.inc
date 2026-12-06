# An acoustic kit on General MIDI keys: a synth kick (36), sampled snare
# (38, rim click 37, snares-off 40), toms (45, 47), hi-hat closed (42),
# pedal (44) and open (46), crash (49) and a bowed ride-like cymbal (51)
# from VCSL. Include after sonomorph's desk.inc (sends to room).

bus acoustic_drums gain=0 hpf=28 comp=-14:3:0.003:0.09:2

inst ac_kick synth bus=acoustic_drums gain=-5 wave=sine pitchenv=26 pitchtime=0.028 attack=0.0005 decay=0.22 sustain=0 release=0.05 drive=0.42
inst ac_kit  sfz=../samples/drums.sfz bus=acoustic_drums pan=0.0 gain=-4 send=room:-9 release=1.0

# Acoustic keys: Kawai grand (VCSL, two layers), upright (VSCO 2 CE),
# Flemish harpsichord (VCSL) and a pipe organ, loud and quiet (VSCO 2 CE).
# Include after sonomorph's desk.inc (sends to room and hall).

bus keys_acoustic gain=0 hpf=30

inst piano         sfz=../samples/piano.sfz         bus=keys_acoustic pan=0.0   gain=-1 send=hall:-12 release=0.6
inst piano_upright sfz=../samples/piano_upright.sfz bus=keys_acoustic pan=0.0   gain=-3 send=room:-10 release=0.4
inst harpsichord   sfz=../samples/harpsichord.sfz   bus=keys_acoustic pan=-0.1  gain=-4 send=room:-10 release=0.25
inst organ         sfz=../samples/organ.sfz         bus=keys_acoustic pan=0.0   gain=-6 send=hall:-8  attack=0.03 release=0.5
inst organ_soft    sfz=../samples/organ_soft.sfz    bus=keys_acoustic pan=0.0   gain=-4 send=hall:-8  attack=0.04 release=0.5

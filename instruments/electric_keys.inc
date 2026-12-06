# Electric keys: an FM piano and an FM clav, sampled from a TX81Z (VCSL).
# Include after sonomorph's desk.inc (sends to room).

bus keys_electric gain=0 hpf=60

inst fm_piano sfz=../samples/fm_piano.sfz bus=keys_electric pan=-0.1 gain=-5 send=room:-9 release=0.4
inst fm_clav  sfz=../samples/fm_clav.sfz  bus=keys_electric pan=0.1  gain=-6 send=room:-11 release=0.15

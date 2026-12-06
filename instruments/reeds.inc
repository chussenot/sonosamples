# Reeds (VCSL): tenor saxophone, sustained and staccato, and a saxello.
# Include after sonomorph's desk.inc (sends to room).

bus reeds gain=0 hpf=70

inst sax_tenor      sfz=../samples/sax_tenor.sfz      bus=reeds pan=0.1   gain=-5 send=room:-8 attack=0.03 release=0.3
inst sax_tenor_stac sfz=../samples/sax_tenor_stac.sfz bus=reeds pan=0.1   gain=-5 send=room:-9 release=0.1
inst saxello        sfz=../samples/saxello.sfz        bus=reeds pan=-0.1  gain=-5 send=room:-8 attack=0.03 release=0.3

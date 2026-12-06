# Woodwinds (VSCO 2 CE): flute, piccolo, oboe, clarinet and bassoon,
# sustained and staccato. Seated centre, behind the strings.
# Include after sonomorph's desk.inc (sends to hall).

inst flute         sfz=../samples/flute_sus.sfz     bus=orchestra pan=-0.1  gain=-4 send=hall:-7 attack=0.06 release=0.45
inst flute_stac    sfz=../samples/flute_stac.sfz    bus=orchestra pan=-0.1  gain=-5 send=hall:-8 release=0.12
inst piccolo       sfz=../samples/piccolo_sus.sfz   bus=orchestra pan=-0.15 gain=-8 send=hall:-7 attack=0.05 release=0.4
inst oboe          sfz=../samples/oboe_sus.sfz      bus=orchestra pan=0.05  gain=-5 send=hall:-7 attack=0.05 release=0.4
inst clarinet      sfz=../samples/clarinet_sus.sfz  bus=orchestra pan=0.1   gain=-4 send=hall:-7 attack=0.05 release=0.45
inst clarinet_stac sfz=../samples/clarinet_stac.sfz bus=orchestra pan=0.1   gain=-5 send=hall:-8 release=0.12
inst bassoon       sfz=../samples/bassoon_sus.sfz   bus=orchestra pan=0.2   gain=-3 send=hall:-8 attack=0.06 release=0.45
inst bassoon_stac  sfz=../samples/bassoon_stac.sfz  bus=orchestra pan=0.2   gain=-4 send=hall:-9 release=0.12

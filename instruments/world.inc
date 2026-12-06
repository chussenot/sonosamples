# World colours (VCSL): kalimba, mbira, balafon, dan tranh, ocarina,
# recorder, harmonica and wine glasses. Include after sonomorph's desk.inc.

bus world gain=0 hpf=50

inst kalimba      sfz=../samples/kalimba.sfz      bus=world pan=-0.2  gain=-4 send=room:-9 release=0.8
inst mbira        sfz=../samples/mbira.sfz        bus=world pan=0.2   gain=-4 send=room:-9 release=0.8
inst balafon      sfz=../samples/balafon.sfz      bus=world pan=-0.1  gain=-4 send=room:-10 release=0.5
inst dan_tranh    sfz=../samples/dan_tranh.sfz    bus=world pan=0.25  gain=-4 send=hall:-10 release=1.0
inst ocarina      sfz=../samples/ocarina.sfz      bus=world pan=0.0   gain=-6 send=hall:-8 attack=0.04 release=0.3
inst recorder     sfz=../samples/recorder.sfz     bus=world pan=-0.15 gain=-6 send=hall:-8 attack=0.04 release=0.3
inst harmonica    sfz=../samples/harmonica.sfz    bus=world pan=0.15  gain=-7 send=room:-9 attack=0.03 release=0.25
inst wine_glasses sfz=../samples/wine_glasses.sfz bus=world pan=0.0   gain=-6 send=hall:-6 attack=0.2 release=1.5

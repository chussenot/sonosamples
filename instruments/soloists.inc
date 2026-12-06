# Soloists (VSCO 2 CE): a solo violin (arco, pizzicato, tremolo), viola
# and contrabass pizzicato, contrabass tremolo, muted trumpet and horn.
# Include after sonomorph's desk.inc (sends to hall).

inst violin_solo      sfz=../samples/violin_solo_sus.sfz  bus=orchestra pan=-0.3 gain=-4 send=hall:-7  attack=0.1 release=0.5
inst violin_solo_pizz sfz=../samples/violin_solo_pizz.sfz bus=orchestra pan=-0.3 gain=-4 send=hall:-9  release=0.3
inst violin_solo_trem sfz=../samples/violin_solo_trem.sfz bus=orchestra pan=-0.3 gain=-5 send=hall:-8  attack=0.15 release=0.5
inst violas_pizz      sfz=../samples/violas_pizz.sfz      bus=orchestra pan=-0.05 gain=-4 send=hall:-9 release=0.3
inst basses_pizz      sfz=../samples/basses_pizz.sfz      bus=orchestra pan=0.55 gain=-3 send=hall:-10 release=0.35
inst basses_trem      sfz=../samples/basses_trem.sfz      bus=orchestra pan=0.55 gain=-4 send=hall:-9  attack=0.2 release=0.5
inst trumpet_muted    sfz=../samples/trumpet_muted.sfz    bus=orchestra pan=0.05 gain=-6 send=hall:-7  attack=0.04 release=0.4
inst horn_muted       sfz=../samples/horn_muted.sfz       bus=orchestra pan=-0.2 gain=-5 send=hall:-7  attack=0.06 release=0.5

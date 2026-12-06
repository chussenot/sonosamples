# Hand percussion on General MIDI keys (VCSL): bongos (60, 61), congas
# (62 muted, 63 open, 64 tumba), tambourine (54), cowbell (56), shaker
# (70), guiro (73 short, 74 long), claves (75), woodblock (76), triangle
# (81), sleigh bells (83) and mark trees (84). No cajon: VCSL has none.
# Include after sonomorph's desk.inc (sends to room).

inst hand_percussion sfz=../samples/hand_percussion.sfz bus=percussion pan=0.1 gain=-4 send=room:-8 release=1.0

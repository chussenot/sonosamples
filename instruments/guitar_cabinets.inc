# Recorded cabinets for sonomorph's guitars: re-voices its guitars_amp bus
# (power chords, palm mutes) with a 4x12 impulse response in place of the
# modelled cabinet: an e606 and an SM57 on a Rockdriver Jr. and a Vintage
# 30 (Jester's Brutal Pack, "Big Bubba"). The amp, its drive and the level
# stay as guitars.inc has them.
# Include after sonomorph's guitars.inc: a bus declared again replaces
# the first declaration, and the instruments on it follow.
# More cabinets: samples/cabinets/jester_brutal/README.md.

bus guitars_amp gain=-12.5 amp=0.85 cab_ir=../samples/cabinets/jester_brutal/big_bubba.flac hpf=90

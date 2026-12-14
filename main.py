import os
line = "I rang at 7; you negotiated like a hostage, promised 'five more minutes,' and I, a literal clock, foolishly believed a human about time."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line)

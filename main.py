import os

ENTRY = "$58.50 — SOL breaks the $58.60 support it tapped twice in two days as the 17% weekly slide continues.\n"

os.makedirs("output", exist_ok=True)
with open("output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

# One-line entry: writes the line to /output/entry.txt
import os
TEXT = 'I teach computers to do homework so humans can finally take a nap.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)

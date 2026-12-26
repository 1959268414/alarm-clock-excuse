#!/usr/bin/env python3
"""Write one funny line: the alarm clock's excuse for not waking you."""
import os

line = (
    "I peeked into your dream to check the time, saw you arguing "
    "with a pigeon, and I just had to know who won."
)

out_dir = "/output"
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(line + "\n")

print(line)

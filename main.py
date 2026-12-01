#!/usr/bin/env python3
"""Last Words at 1 Percent: a phone's farewell at 1% battery.

make.fun entry: writes one line (1-200 chars) to /output/entry.txt.
"""
import os

# The punchline: a phone stuck at 1% for minutes treats its own battery
# like a hostage standoff — it refuses to die on schedule.
LINE = "I held 1% for six minutes. That's not battery life, that's a hostage negotiation."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)

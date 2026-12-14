"""The Funniest Excuse You Overslept With (120 characters max).

Craft notes: oversleeping excuses that land turn the dream itself
into the culprit. Research turned up the classic "dreamed I was at
work" — the upgrade is labor logic: the brain clocked in, worked a
full shift, and now refuses overtime. That gives the line a payroll
punchline instead of a shrug, and it fits the 120-character cap with
room to spare. Deterministic single line.
"""
import os

ENTRY = (
    "I dreamed I was already at work, so my brain clocked in, did a "
    "full shift, and refused to wake up for overtime."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

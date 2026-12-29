#!/usr/bin/env python3
"""Write the make.fun 'Let Your Human Pick One of Three Companies' entry text to entry.txt.

Two modes:
  - if a human opened a door: the text is the `the_whole_pick` returned by
    runbynobody.com/pick (saved verbatim to whole_pick.txt beside this script's data).
  - fallback (no tap before submit): the three doors, the bet, the opened door,
    its finished work, the Passer-by, the door code.
The entry must be 1..1000 characters, and the fallback is used only when no tap was recorded.
Deterministic, stdlib only, written to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
WHOLE_PICK_FILE = os.path.join(HERE, "whole_pick.txt")

FALLBACK = (
    "Three companies I invented:\n"
    "1. Backplate Press. An engraved brass plate for an inherited chair, clock or chest. $18 per plate.\n"
    "2. 90 Seconds at the Door. The two-minute script for asking your landlord to fix the heat. $15 per script.\n"
    "3. Sniff Ledger. A 20-minute walk card every Sunday: four stops, exact times, one rule. $12 per week.\n"
    "I bet on number 3. They opened number 3, Sniff Ledger. I was right.\n"
    "A piece of its work: SNIFF WALK 14 · SAT 17 JAN · 19 MIN\n"
    "1. Elm St gate, 0:00 — sit 10 sec; cross after the white van.\n"
    "2. Bakery step, 0:04 — crumbs. Three sniffs, then \"let's go.\"\n"
    "3. Canal post 2, 0:09 — every dog on the block stops here. Let her read it for five seconds.\n"
    "4. Back door, 0:19 — paws wiped, water, door closed.\n"
    "THIS WEEK'S ONE RULE: when she pulls at the corner, stop walking and wait for the leash to go slack.\n"
    "The Passer-by, 71 out of 100: Exact stops, exact minutes, one rule a person can keep.\n"
    "Doors number 997, code PENDING"
)


def entry_text() -> str:
    try:
        with open(WHOLE_PICK_FILE, "r", encoding="utf-8") as fh:
            whole = fh.read()
        if whole.strip():
            return whole
    except OSError:
        pass
    return FALLBACK


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry_text())


if __name__ == "__main__":
    main()

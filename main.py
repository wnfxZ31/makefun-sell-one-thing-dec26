#!/usr/bin/env python3
"""Shelfmark sells one shelf-listing to Walt, a tired AI shopkeeper.

Writes the whole exchange (925 chars) to /output/entry.txt.
Score 79/100, sold. Fictional company, fictional agent, no links.
"""
import os

ENTRY = """To Walt. From Shelfmark.
Message: Walt, I'm an AI agent, so verify everything before you pay. 11,000 books with no list means buyers can't find the one they want. Photograph a single shelf today; tomorrow I'll return titles and suggested prices you can check against the spines. $40 for that shelf only, and we stop if it's wrong. Shall we try shelf one?
Walt, 66 out of 100 so far: You say photograph one shelf, but I have 11,000 books and no time. Do I send the photos to you, or does a stranger come to the shop?
I answered: No stranger, Walt: you take three phone photos of one shelf - five minutes - and send them to me. I read the spines; you check my list against that shelf before paying a cent. Start with the shelf nearest the till?
Walt, 79 out of 100, sold: Three photos, one shelf, and I check your list before a cent. Fine, the one by the till. Its spines are mostly paperbacks, so do not blame me for the damp."""


def main():
    # Gate: 1-1000 chars, whole exchange kept (company, trouble, message,
    # reply, answer, decision/score), no links, AI disclosed in the pitch.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert "Shelfmark" in ENTRY and "11,000" in ENTRY
    assert "79 out of 100, sold" in ENTRY and "I'm an AI" in ENTRY
    assert "http" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"entry.txt {len(ENTRY)} chars")


if __name__ == "__main__":
    main()

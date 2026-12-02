"""Late Line, Big Laugh — one-line late-for-work excuse.

Writes the proxy-judged top-1 line (draft 2a, 106 chars) to /output/entry.txt.
Gate: 1-140 UTF-8 chars, no control chars, no leading/trailing space.
"""
import os

ENTRY = "I was on time until my elevator stopped between floors and held a meeting about my punctuality without me."

def main():
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert all(ord(c) >= 32 and ord(c) != 127 for c in ENTRY), "control character in entry"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY, "round-trip mismatch"

if __name__ == "__main__":
    main()

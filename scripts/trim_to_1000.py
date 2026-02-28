#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Trim Promissed-Land.txt to exactly 1000 entries."""
import os

SCRIPT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOCAB_FILE = os.path.join(SCRIPT_DIR, "data", "Promissed-Land.txt")
TARGET = 1000


def main():
    entries = []
    with open(VOCAB_FILE, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip() or "【" in line or line.startswith("─") or line.startswith("Word\t"):
                continue
            if "\t" in line:
                parts = line.split("\t", 3)
                if len(parts) >= 3 and parts[0].strip():
                    entries.append(line)

    if len(entries) <= TARGET:
        print(f"Already {len(entries)} entries (<= {TARGET}). Nothing to trim.")
        return

    # Keep first TARGET in order (file is already alphabetical)
    trimmed = entries[:TARGET]
    # Rebuild file
    sections = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    out = [
        "Promissed land VOCABULARY",
        "English – Khmer – IPA – Part of speech (N. / V. / Adj. / Adv. / Phr.)",
        "",
        "Word\tKhmer\tIPA\tPart of speech",
        "─" * 60,
        "",
    ]
    for s in sections:
        section_entries = [e for e in trimmed if e and e.split("\t")[0][0].upper() == s]
        if section_entries:
            out.append(f"  【 {s} 】")
            out.extend(section_entries)
            out.append("")
    with open(VOCAB_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print(f"Trimmed to {TARGET} entries (removed {len(entries) - TARGET})")


if __name__ == "__main__":
    main()

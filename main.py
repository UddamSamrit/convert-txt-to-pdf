#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Convert vocabulary TXT to PDF and/or MP3. Entry point."""
import argparse
import os
import re
import sys
import unicodedata
import warnings

# Suppress urllib3 LibreSSL/OpenSSL warning (system Python uses LibreSSL)
warnings.filterwarnings("ignore", message=".*urllib3.*OpenSSL.*")

try:
    sys.stdout.reconfigure(encoding='utf-8')
except (AttributeError, OSError):
    pass

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(SCRIPT_DIR, "data")


def _parse_vocabulary(lines):
    """Parse vocabulary file into rows (for PDF), words (for MP3), and quiz (Q&A from book)."""
    rows = []
    words = []
    quiz = []
    for line in lines:
        line = line.strip()
        if not line or line.startswith("─") or line.startswith("Word\t"):
            continue
        if line.startswith("═") or "READING COMPREHENSION QUIZ" in line:
            continue
        if "【" in line and "】" in line:
            section_letter = line.replace("【", "").replace("】", "").strip()
            rows.append(("section", section_letter, "", "", ""))
            continue
        # Quiz lines: Q1.\tQuestion\tA1.\tAnswer (4 parts)
        # Or with Khmer: Q1.\tQuestion\tQuestion_Khmer\tA1.\tAnswer\tAnswer_Khmer (6 parts)
        if re.match(r"^Q\d+\.\t", line) and re.search(r"\tA\d+\.\t", line):
            parts = line.split("\t")
            if len(parts) >= 6:
                # (q, a, q_khmer, a_khmer)
                quiz.append((parts[1].strip(), parts[4].strip(), parts[2].strip(), parts[5].strip()))
            elif len(parts) >= 4:
                quiz.append((parts[1].strip(), parts[3].strip(), None, None))
            continue
        if "\t" in line:
            parts = line.split("\t", 3)
            if len(parts) >= 3:
                word = parts[0].strip()
                khmer = unicodedata.normalize("NFC", parts[1].strip())
                ipa = unicodedata.normalize("NFC", parts[2].strip())
                wtype = parts[3].strip() if len(parts) >= 4 else "N."
                rows.append(("data", word, khmer, ipa, wtype))
                if word:
                    words.append(word)
    return rows, words, quiz


def main():
    parser = argparse.ArgumentParser(description="Convert vocabulary TXT to PDF and/or MP3")
    parser.add_argument("input", nargs="?", default="Promissed-Land.txt", help="Input TXT file")
    parser.add_argument("--pdf", action="store_true", default=True, help="Generate PDF (default)")
    parser.add_argument("--no-pdf", action="store_false", dest="pdf", help="Skip PDF")
    parser.add_argument("--mp3", action="store_true", default=True, help="Generate MP3 (default)")
    parser.add_argument("--no-mp3", action="store_false", dest="mp3", help="Skip MP3")
    args = parser.parse_args()

    input_name = args.input
    if not input_name.endswith(".txt"):
        input_name = input_name + ".txt"
    output_name = input_name[:-4] + ".pdf"

    input_path = os.path.join(DATA_DIR, input_name)
    if not os.path.exists(input_path):
        sys.exit(f"File not found: {input_path}")

    with open(input_path, "r", encoding="utf-8", errors="replace") as f:
        content = f.read()

    lines = content.split("\n")
    rows, words, quiz = _parse_vocabulary(lines)
    title_line1 = lines[0].strip() if len(lines) > 0 else "A–Z VOCABULARY"
    title_line2 = lines[1].strip() if len(lines) > 1 else "English – Khmer – IPA – Part of speech"

    if args.pdf:
        from service.text_to_pdf import generate as generate_pdf
        generate_pdf(rows, title_line1, title_line2, output_name, quiz=quiz)

    if args.mp3:
        from service.text_to_mp3 import generate as generate_mp3
        mp3_name = input_name[:-4] + ".mp3"
        entries = [(r[1], r[2]) for r in rows if r[0] == "data" and r[1]]  # (word, khmer)
        generate_mp3(entries, mp3_name, quiz=quiz)


if __name__ == "__main__":
    try:
        main()
    except UnicodeDecodeError as e:
        sys.exit(f"Unicode error reading file: {e}")
    except UnicodeEncodeError as e:
        sys.exit(f"Unicode error: {e}")

#!/usr/bin/env python3
"""Add Khmer translations to quiz lines (4-part -> 6-part format)."""
import os
import re
import sys
import time

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(PROJECT_DIR, "data")

try:
    from deep_translator import GoogleTranslator
except ImportError:
    print("Run: pip install deep-translator")
    sys.exit(1)


def translate_batch(texts, delay=0.5):
    """Translate list of English texts to Khmer."""
    translator = GoogleTranslator(source="en", target="km")
    results = []
    for i, t in enumerate(texts):
        if not t or not t.strip():
            results.append("")
            continue
        try:
            out = translator.translate(text=t)
            if out:
                # Remove ZWSP/U+200B and ZWNJ/U+200C (Google Translate adds these to Khmer)
                out = out.replace("\u200b", "").replace("\u200c", "")
            results.append(out or "")
        except Exception as e:
            print(f"  Error translating: {t[:50]}... -> {e}")
            results.append("")
        if (i + 1) % 5 == 0:
            time.sleep(delay)
    return results


def main():
    input_name = sys.argv[1] if len(sys.argv) > 1 else "Promissed-Land.txt"
    path = os.path.join(DATA_DIR, input_name)
    if not os.path.exists(path):
        sys.exit(f"Not found: {path}")

    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    lines = content.split("\n")
    new_lines = []
    in_quiz = False
    quiz_lines = []
    quiz_start = -1

    for i, line in enumerate(lines):
        if "READING COMPREHENSION QUIZ" in line:
            in_quiz = True
            quiz_start = len(new_lines)
        if in_quiz and re.match(r"^Q\d+\.\t", line) and re.search(r"\tA\d+\.\t", line):
            parts = line.split("\t")
            if len(parts) >= 4 and len(parts) < 6:
                quiz_lines.append((i, parts, len(new_lines)))
                new_lines.append(None)  # placeholder
                continue
        new_lines.append(line)

    if not quiz_lines:
        print("No 4-part quiz lines to translate.")
        return

    print(f"Translating {len(quiz_lines)} Q&A pairs to Khmer...")
    questions = [p[1] for p in quiz_lines]
    q_texts = [parts[1] for _, parts, _ in quiz_lines]
    a_texts = [parts[3] for _, parts, _ in quiz_lines]

    q_km = translate_batch(q_texts)
    time.sleep(1)
    a_km = translate_batch(a_texts)

    for (orig_i, parts, idx), qk, ak in zip(quiz_lines, q_km, a_km):
        # Format: Q1.\tQuestion\tQ_Khmer\tA1.\tAnswer\tA_Khmer
        new_line = f"{parts[0]}\t{parts[1]}\t{qk}\t{parts[2]}\t{parts[3]}\t{ak}"
        new_lines[idx] = new_line

    # Remove placeholders (already replaced above)
    content_new = "\n".join(new_lines)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content_new)
    print(f"Updated {path} with {len(quiz_lines)} Khmer translations.")


if __name__ == "__main__":
    main()

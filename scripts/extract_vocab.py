#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Extract unique words from a book text file and find vocabulary missing from Promissed-Land.txt.
Usage: python scripts/extract_vocab.py path/to/book.txt
Output: data/vocab-to-add.txt (words to add with placeholder for Khmer/IPA)
"""
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(SCRIPT_DIR, "data")
VOCAB_FILE = os.path.join(DATA_DIR, "Promissed-Land.txt")

# Common English words to skip
STOP_WORDS = {
    "a", "an", "the", "and", "or", "but", "in", "on", "at", "to", "for",
    "of", "with", "by", "from", "as", "is", "was", "are", "were", "be",
    "been", "being", "have", "has", "had", "do", "does", "did", "will",
    "would", "could", "should", "may", "might", "must", "shall", "can",
    "need", "dare", "ought", "used", "it", "its", "this", "that", "these",
    "those", "i", "you", "he", "she", "we", "they", "my", "your", "his",
    "her", "our", "their", "me", "him", "them", "us", "what", "which",
    "who", "whom", "when", "where", "why", "how", "all", "each", "every",
    "both", "few", "more", "most", "other", "some", "such", "no", "nor",
    "not", "only", "own", "same", "so", "than", "too", "very", "just",
    "about", "into", "through", "during", "before", "after", "above",
    "below", "up", "down", "out", "off", "over", "under", "again",
    "further", "then", "once", "here", "there", "if", "because", "until",
    "while", "although", "though", "after", "before", "when", "where",
}


def load_existing_words():
    """Load words already in Promissed-Land.txt."""
    words = set()
    if not os.path.exists(VOCAB_FILE):
        return words
    with open(VOCAB_FILE, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.strip()
            if "\t" in line and not line.startswith("Word\t") and "【" not in line:
                parts = line.split("\t", 1)
                word = parts[0].strip()
                if word and word[0].isalpha():
                    words.add(word.lower())
                    # Also add base form for common variations
                    if word.endswith("s") and len(word) > 2:
                        words.add(word[:-1].lower())
                    elif word.endswith("ed") and len(word) > 3:
                        words.add(word[:-2].lower())
                    elif word.endswith("ing") and len(word) > 4:
                        words.add(word[:-3].lower())
    return words


def extract_words_from_text(text):
    """Extract unique words from book text."""
    text = text.lower()
    # Remove common punctuation, keep hyphens within words
    words = re.findall(r"[a-z]+(?:'[a-z]+)?(?:-[a-z]+)*", text)
    seen = set()
    for w in words:
        if len(w) < 3:
            continue
        if w in STOP_WORDS:
            continue
        if w not in seen:
            seen.add(w)
            yield w


def main():
    if len(sys.argv) < 2:
        print("Usage: python scripts/extract_vocab.py <book.txt>")
        print("Extracts vocabulary from book text and lists words missing from Promissed-Land.txt")
        sys.exit(1)
    book_path = sys.argv[1]
    if not os.path.exists(book_path):
        print(f"File not found: {book_path}")
        sys.exit(1)
    existing = load_existing_words()
    with open(book_path, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()
    book_words = list(extract_words_from_text(text))
    missing = [w for w in book_words if w not in existing]
    # Sort by frequency (simple: keep order, remove duplicates)
    seen = set()
    unique_missing = []
    for w in missing:
        if w not in seen:
            seen.add(w)
            unique_missing.append(w)
    unique_missing.sort(key=str.lower)
    output_path = os.path.join(DATA_DIR, "vocab-to-add.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("# Words from book missing from Promissed-Land.txt\n")
        f.write("# Format: Word\tKhmer\tIPA\tPart of speech\n")
        f.write("# Add Khmer, IPA, and Part of speech (N./V./Adj./Adv./Phr.)\n\n")
        for w in unique_missing:
            f.write(f"{w.capitalize()}\t\t\tN.\n")
    print(f"Found {len(unique_missing)} words to add. Output: {output_path}")


if __name__ == "__main__":
    main()

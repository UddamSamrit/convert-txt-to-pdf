#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Convert vocabulary text to PDF using fpdf2 (HarfBuzz text shaping for Khmer)."""
import logging
import os
import sys
import unicodedata

# Suppress font subsetting warnings (Silt/feat/morx tables)
logging.getLogger("fontTools.subset").setLevel(logging.ERROR)

try:
    sys.stdout.reconfigure(encoding='utf-8')
except (AttributeError, OSError):
    pass

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(SCRIPT_DIR, "data")
RESULT_DIR = os.path.join(SCRIPT_DIR, "result")
TABLE_WIDTH = 175
FOOTER_KHMER = "រៀបរៀង ៖ សំរិត ឧត្តម"
FOOTER_ENGLISH = "Compiled by: SAMRIT UDDAM"


def _draw_footer(pdf):
    pdf.set_y(-18)
    table_x = (pdf.w - TABLE_WIDTH) / 2
    # Line 1: page number (left) | Khmer (right)
    pdf.set_x(table_x)
    pdf.set_font("Helvetica", size=8)
    pdf.cell(w=30, h=5, text=str(pdf.page_no()), align="L")
    pdf.set_x(table_x)
    pdf.set_font("Khmer", size=7)
    pdf.set_fallback_fonts(["CharisSIL"])
    pdf.cell(w=TABLE_WIDTH, h=5, text=FOOTER_KHMER, align="R", new_x="LMARGIN", new_y="NEXT")
    # Line 2: English (right)
    pdf.set_x(table_x)
    pdf.set_font("CharisSIL", size=7)
    pdf.cell(w=TABLE_WIDTH, h=5, text=FOOTER_ENGLISH, align="R")


FONT_IPA = os.path.join(SCRIPT_DIR, "fonts", "CharisSIL-Regular.ttf")
FONT_KHMER = os.path.join(SCRIPT_DIR, "fonts", "Khmer.ttf")


def main():
    # data/Promissed-Land.txt → result/Promissed-Land.pdf
    input_name = sys.argv[1] if len(sys.argv) > 1 else "Promissed-Land.txt"
    if not input_name.endswith(".txt"):
        input_name = input_name + ".txt"
    output_name = input_name[:-4] + ".pdf"

    input_path = os.path.join(DATA_DIR, input_name)
    if not os.path.exists(input_path):
        sys.exit(f"File not found: {input_path}")

    os.makedirs(RESULT_DIR, exist_ok=True)

    with open(
        input_path,
        "r",
        encoding="utf-8",
        errors="replace",
    ) as f:
        content = f.read()

    lines = content.split("\n")
    title_line1 = lines[0].strip() if len(lines) > 0 else "A–Z VOCABULARY"
    title_line2 = lines[1].strip() if len(lines) > 1 else "English – Khmer – IPA"

    from fpdf import FPDF
    from fpdf.fonts import FontFace

    pdf = FPDF()
    pdf.set_margins(left=5, top=10, right=10)
    pdf.add_page()
    pdf.set_text_shaping(True)  # Required for Khmer (HarfBuzz)

    # Add fonts with explicit family names
    pdf.add_font(family="CharisSIL", fname=FONT_IPA)
    pdf.add_font(family="Khmer", fname=FONT_KHMER)

    # Title (centered) - lines 1–2 from file
    pdf.set_font("CharisSIL", size=18)
    pdf.cell(w=0, h=8, text=title_line1, align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("CharisSIL", size=10)
    pdf.cell(w=0, h=6, text=title_line2, align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    # Footer on each page (Khmer + English)
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.footer = lambda: _draw_footer(pdf)

    # Parse vocabulary (skip title lines)
    rows = []
    for line in lines:
        line = line.strip()
        if not line or line.startswith("─") or line == "Word\tKhmer\tIPA":
            continue
        if "【" in line and "】" in line:
            section_letter = line.replace("【", "").replace("】", "").strip()
            rows.append(("section", section_letter, "", ""))
            continue
        if "\t" in line:
            parts = line.split("\t", 2)
            if len(parts) >= 3:
                word = parts[0].strip()
                khmer = unicodedata.normalize("NFC", parts[1].strip())
                ipa = unicodedata.normalize("NFC", parts[2].strip())
                rows.append(("data", word, khmer, ipa))

    # Table (headings_style without bold - we use custom fonts that may not have bold)
    from fpdf.fonts import FontFace
    col_w = (45, 70, 60)
    headings_style = FontFace(fill_color=232)
    with pdf.table(
        width=TABLE_WIDTH,
        col_widths=col_w,
        first_row_as_headings=True,
        headings_style=headings_style,
        text_align=("L", "C", "C"),  # Word left, Khmer center, IPA center
    ) as table:
        header = table.row()
        pdf.set_font("Helvetica", size=9)
        header.cell("Word")
        pdf.set_font("Khmer", size=9)
        header.cell("Khmer")
        pdf.set_font("CharisSIL", size=9)
        header.cell("IPA")

        for row_type, a, b, c in rows:
            row = table.row()
            if row_type == "section":
                pdf.set_font("Helvetica", size=9)
                pdf.set_font("CharisSIL", size=9)
                row.cell(f"  [ {a} ]", colspan=3, style=FontFace(fill_color=240))
            else:
                pdf.set_font("Helvetica", size=9)
                row.cell(a)
                pdf.set_font("Khmer", size=10)
                row.cell(b)
                pdf.set_font("CharisSIL", size=9)
                row.cell(c)

    output_path = os.path.join(RESULT_DIR, output_name)
    pdf.output(output_path)
    print("Created", output_path)


if __name__ == "__main__":
    try:
        main()
    except UnicodeDecodeError as e:
        sys.exit(f"Unicode error reading file: {e}")
    except UnicodeEncodeError as e:
        sys.exit(f"Unicode error: {e}")

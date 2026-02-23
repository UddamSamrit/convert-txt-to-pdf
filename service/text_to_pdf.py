"""Generate PDF from vocabulary data."""
import logging
import os

from fpdf import FPDF
from fpdf.fonts import FontFace

# Suppress font subsetting warnings
logging.getLogger("fontTools.subset").setLevel(logging.ERROR)

SCRIPT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULT_DIR = os.path.join(SCRIPT_DIR, "result")
PDF_DIR = os.path.join(RESULT_DIR, "pdf")
TABLE_WIDTH = 175
FOOTER_KHMER = "រៀបរៀង ៖ សំរិត ឧត្តម"
FOOTER_ENGLISH = "Compiled by: SAMRIT UDDAM"
FONT_IPA = os.path.join(SCRIPT_DIR, "fonts", "CharisSIL-Regular.ttf")
FONT_KHMER = os.path.join(SCRIPT_DIR, "fonts", "Khmer.ttf")


def _draw_footer(pdf):
    pdf.set_y(-18)
    table_x = (pdf.w - TABLE_WIDTH) / 2
    pdf.set_x(table_x)
    pdf.set_font("Helvetica", size=8)
    pdf.cell(w=30, h=5, text=str(pdf.page_no()), align="L")
    pdf.set_x(table_x)
    pdf.set_font("Khmer", size=7)
    pdf.set_fallback_fonts(["CharisSIL"])
    pdf.cell(w=TABLE_WIDTH, h=5, text=FOOTER_KHMER, align="R", new_x="LMARGIN", new_y="NEXT")
    pdf.set_x(table_x)
    pdf.set_font("Helvetica", size=7)
    pdf.cell(w=TABLE_WIDTH, h=5, text=FOOTER_ENGLISH, align="R")


def generate(rows, title_line1, title_line2, output_name):
    """Generate PDF file from vocabulary rows."""
    os.makedirs(PDF_DIR, exist_ok=True)
    pdf = FPDF()
    pdf.set_margins(left=5, top=8, right=10)
    pdf.add_page()
    pdf.set_text_shaping(True)
    pdf.add_font(family="CharisSIL", fname=FONT_IPA)
    pdf.add_font(family="Khmer", fname=FONT_KHMER)

    pdf.set_font("CharisSIL", size=16)
    pdf.cell(w=0, h=6, text=title_line1, align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("CharisSIL", size=9)
    pdf.cell(w=0, h=5, text=title_line2, align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.footer = lambda: _draw_footer(pdf)

    col_w = (40, 55, 55, 25)
    headings_style = FontFace(fill_color=232)
    with pdf.table(
        width=TABLE_WIDTH,
        col_widths=col_w,
        first_row_as_headings=True,
        headings_style=headings_style,
        text_align=("L", "C", "C", "C"),
    ) as table:
        header = table.row()
        pdf.set_font("Helvetica", size=9)
        header.cell("Word")
        pdf.set_font("Helvetica", size=9)
        header.cell("Khmer")
        pdf.set_font("CharisSIL", size=9)
        header.cell("IPA")
        pdf.set_font("Helvetica", size=8)
        header.cell("Part of speech")

        for row_type, *cells in rows:
            row = table.row()
            if row_type == "section":
                pdf.set_font("Helvetica", size=9)
                pdf.set_font("CharisSIL", size=9)
                row.cell(f"  [ {cells[0]} ]", colspan=4, style=FontFace(fill_color=240))
            else:
                word, khmer, ipa, wtype = cells[0], cells[1], cells[2], cells[3]
                pdf.set_font("Helvetica", size=9)
                row.cell(word)
                pdf.set_font("Khmer", size=10)
                row.cell(khmer)
                pdf.set_font("CharisSIL", size=9)
                row.cell(ipa)
                pdf.set_font("Helvetica", size=8)
                row.cell(wtype)

    output_path = os.path.join(PDF_DIR, output_name)
    pdf.output(output_path)
    print("Created", output_path)

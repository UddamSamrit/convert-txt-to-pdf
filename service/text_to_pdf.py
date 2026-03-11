"""Generate PDF from vocabulary data."""
import logging
import os

from fpdf import FPDF
from fpdf.fonts import FontFace
from fpdf.enums import WrapMode, Align

# Suppress font subsetting warnings
logging.getLogger("fontTools.subset").setLevel(logging.ERROR)

SCRIPT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULT_DIR = os.path.join(SCRIPT_DIR, "result")
PDF_DIR = os.path.join(RESULT_DIR, "pdf")
FOOTER_KHMER = "រៀបរៀង ៖ សំរិត ឧត្តម"
FOOTER_ENGLISH = "Compiled by: SAMRIT UDDAM"
FONT_IPA = os.path.join(SCRIPT_DIR, "fonts", "CharisSIL-Regular.ttf")
FONT_KHMER = os.path.join(SCRIPT_DIR, "fonts", "Khmer.ttf")
FONT_SIZE_BODY = 8


def _draw_footer(pdf):
    pdf.set_y(-14)
    content_w = pdf.w - pdf.l_margin - pdf.r_margin
    pdf.set_x(pdf.l_margin)
    pdf.set_font("Helvetica", size=7)
    pdf.cell(w=25, h=4, text=str(pdf.page_no()), align="L")
    pdf.set_x(pdf.l_margin)
    pdf.set_font("Khmer", size=6)
    pdf.set_fallback_fonts(["CharisSIL"])
    pdf.cell(w=content_w, h=4, text=FOOTER_KHMER, align="R", new_x="LMARGIN", new_y="NEXT")
    pdf.set_x(pdf.l_margin)
    pdf.set_font("Helvetica", size=6)
    pdf.cell(w=content_w, h=4, text=FOOTER_ENGLISH, align="R")


def generate(rows, title_line1, title_line2, output_name, quiz=None, book_name=None, searchable_terms=None, wealth_files=None, wealth_principles=None):
    """Generate PDF file from vocabulary rows and optional reading comprehension quiz."""
    os.makedirs(PDF_DIR, exist_ok=True)
    pdf = FPDF(format="A4")
    pdf.set_margins(left=10, top=8, right=10)
    pdf.add_page()
    content_width = pdf.w - pdf.l_margin - pdf.r_margin
    pdf.set_text_shaping(True)
    pdf.add_font(family="CharisSIL", fname=FONT_IPA)
    pdf.add_font(family="Khmer", fname=FONT_KHMER)

    pdf.set_font("CharisSIL", size=16)
    pdf.cell(w=0, h=6, text=title_line1, align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("CharisSIL", size=9)
    pdf.cell(w=0, h=5, text=title_line2, align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.footer = lambda: _draw_footer(pdf)

    col_w = (40, 60, 58, 22)  # sums to 180, scales to content_width
    headings_style = FontFace(fill_color=232)
    with pdf.table(
        width=content_width,
        col_widths=col_w,
        first_row_as_headings=True,
        headings_style=headings_style,
        text_align=("L", "C", "C", "C"),
        wrapmode=WrapMode.CHAR,
        line_height=1.3 * pdf.font_size,
        padding=1,
        align=Align.L,
    ) as table:
        header = table.row()
        pdf.set_font("Helvetica", size=FONT_SIZE_BODY)
        header.cell("Word")
        pdf.set_font("Helvetica", size=FONT_SIZE_BODY)
        header.cell("Khmer")
        pdf.set_font("CharisSIL", size=FONT_SIZE_BODY)
        header.cell("IPA")
        pdf.set_font("Helvetica", size=FONT_SIZE_BODY)
        header.cell("Part of speech")

        for row_type, *cells in rows:
            row = table.row()
            if row_type == "section":
                pdf.set_font("Helvetica", size=FONT_SIZE_BODY)
                row.cell(f"  [ {cells[0]} ]", colspan=4, style=FontFace(fill_color=240))
            else:
                word, khmer, ipa, wtype = cells[0], cells[1], cells[2], cells[3]
                pdf.set_font("Helvetica", size=FONT_SIZE_BODY)
                row.cell(word)
                pdf.set_font("Khmer", size=FONT_SIZE_BODY)
                row.cell(khmer)
                pdf.set_font("CharisSIL", size=FONT_SIZE_BODY)
                row.cell(ipa)
                pdf.set_font("Helvetica", size=FONT_SIZE_BODY)
                row.cell(wtype)

    # Searchable terms (same table as vocabulary: Term | Khmer | IPA | Part of speech)
    if searchable_terms:
        pdf.ln(6)
        pdf.set_font("Helvetica", "B", size=12)
        pdf.cell(w=0, h=8, text="Searchable Terms", align="L", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", size=7, style="I")
        pdf.cell(w=0, h=5, text="Key concepts (same format as vocabulary)", align="L", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(4)
        col_w = (40, 60, 58, 22)
        with pdf.table(
            width=content_width,
            col_widths=col_w,
            first_row_as_headings=True,
            headings_style=headings_style,
            text_align=("L", "C", "C", "C"),
            wrapmode=WrapMode.CHAR,
            line_height=1.3 * pdf.font_size,
            padding=1,
            align=Align.L,
        ) as table:
            header = table.row()
            pdf.set_font("Helvetica", size=FONT_SIZE_BODY)
            header.cell("Word")
            pdf.set_font("Helvetica", size=FONT_SIZE_BODY)
            header.cell("Khmer")
            pdf.set_font("CharisSIL", size=FONT_SIZE_BODY)
            header.cell("IPA")
            pdf.set_font("Helvetica", size=FONT_SIZE_BODY)
            header.cell("Part of speech")
            for term, khmer, ipa, wtype in searchable_terms:
                row = table.row()
                pdf.set_font("Helvetica", size=FONT_SIZE_BODY)
                row.cell(term)
                pdf.set_font("Khmer", size=FONT_SIZE_BODY)
                row.cell(khmer)
                pdf.set_font("CharisSIL", size=FONT_SIZE_BODY)
                row.cell(ipa)
                pdf.set_font("Helvetica", size=FONT_SIZE_BODY)
                row.cell(wtype)

    # Reading comprehension quiz (from book)
    if quiz:
        pdf.add_page()
        pdf.set_font("Helvetica", "B", size=12)
        pdf.cell(w=0, h=8, text="Reading Comprehension Quiz", align="L", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", size=FONT_SIZE_BODY)
        book_name = book_name or (title_line1.replace(" VOCABULARY", "").strip() if title_line1 else "the book")
        pdf.cell(w=0, h=5, text=f"(You must be able to answer these after finishing {book_name}.)", align="L", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", size=7, style="I")
        pdf.multi_cell(w=content_width, h=4, text="Questions: 20 questions covering money blueprint, wealth files, declarations, T-F-A-R, victim mindset, transformation, root vs fruit, Law of Attraction, thermostat, and more.", align="L")
        pdf.ln(4)
        for i, item in enumerate(quiz, 1):
            q, a = item[0], item[1]
            q_km = item[2] if len(item) > 2 else None
            a_km = item[3] if len(item) > 3 else None
            pdf.set_font("Helvetica", "B", size=FONT_SIZE_BODY)
            pdf.multi_cell(w=content_width, h=4, text=f"Q. {q}", align="L")
            pdf.ln(1)
            if q_km:
                pdf.set_font("Khmer", size=FONT_SIZE_BODY)
                pdf.multi_cell(w=content_width, h=4, text=f"T. {q_km}", align="L", wrapmode=WrapMode.CHAR)
                pdf.ln(1)
            pdf.set_font("Helvetica", "B", size=FONT_SIZE_BODY)
            pdf.multi_cell(w=content_width, h=4, text=f"A. {a}", align="L")
            pdf.ln(1)
            if a_km:
                pdf.set_font("Khmer", size=FONT_SIZE_BODY)
                pdf.multi_cell(w=content_width, h=4, text=f"T. {a_km}", align="L", wrapmode=WrapMode.CHAR)
                pdf.ln(1)
            pdf.ln(1)

    # Shared layout for Wealth Files and Wealth Principles (same margins and spacing)
    NUM_W = 10
    BODY_W = content_width - NUM_W
    SECTION_TOP_GAP = 5
    LINE_H = 4
    GAP_AFTER_ENGLISH = 1
    GAP_AFTER_ITEM = 2

    def _write_wealth_item(pdf, num, english_text, trans_lines, num_w, body_w):
        # Ensure we start at left margin so number and content never merge with previous item
        pdf.set_x(pdf.l_margin)
        pdf.set_font("Helvetica", "B", size=FONT_SIZE_BODY)
        pdf.cell(w=num_w, h=LINE_H, text=f"{num}.", align="L")
        pdf.set_font("CharisSIL", size=FONT_SIZE_BODY)
        pdf.multi_cell(w=body_w, h=LINE_H, text=english_text, align="L", wrapmode=WrapMode.CHAR)
        if trans_lines:
            pdf.ln(GAP_AFTER_ENGLISH)
            pdf.set_font("Khmer", size=FONT_SIZE_BODY)
            pdf.set_fallback_fonts(["CharisSIL"])
            for line in trans_lines:
                pdf.set_x(pdf.l_margin + num_w)
                pdf.multi_cell(w=body_w, h=LINE_H, text=f"T. {line}", align="L", wrapmode=WrapMode.CHAR)
        pdf.ln(GAP_AFTER_ITEM)

    # Wealth Files (all 17 - Rich vs Poor)
    if wealth_files:
        pdf.add_page()
        pdf.set_font("Helvetica", "B", size=12)
        pdf.cell(w=0, h=8, text="Wealth Files (All 17)", align="L", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", size=7, style="I")
        pdf.cell(w=0, h=5, text="Rich vs Poor mindset - summary from the book", align="L", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(SECTION_TOP_GAP)
        for item in wealth_files:
            num, rich, poor = item[0], item[1], item[2]
            rich_km = item[3] if len(item) > 3 else None
            poor_km = item[4] if len(item) > 4 else None
            # One T. line per item: combine Rich and Poor Khmer on one line
            if rich_km and poor_km:
                trans = [f"{rich_km}  |  {poor_km}"]
            elif rich_km or poor_km:
                trans = [rich_km or poor_km]
            else:
                trans = []
            _write_wealth_item(pdf, num, f"Rich: {rich}  |  Poor: {poor}", trans, NUM_W, BODY_W)

    # Wealth Principles (all 17 - Summary) with Khmer
    if wealth_principles:
        pdf.add_page()
        pdf.set_font("Helvetica", "B", size=12)
        pdf.cell(w=0, h=8, text="Wealth Principles (All 17)", align="L", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", size=7, style="I")
        pdf.cell(w=0, h=5, text="Summary of key principles from the book (with Khmer)", align="L", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(SECTION_TOP_GAP)
        for item in wealth_principles:
            num, text = item[0], item[1]
            text_km = item[2] if len(item) > 2 else None
            trans = [text_km] if text_km else []
            _write_wealth_item(pdf, num, text, trans, NUM_W, BODY_W)

    output_path = os.path.join(PDF_DIR, output_name)
    pdf.output(output_path)
    print("Created", output_path)

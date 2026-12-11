"""Build the TS SSC Class X English glossary / synonyms / antonyms PDF.

Usage: python3 build_pdf.py [output.pdf]
"""
import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (KeepTogether, PageBreak, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

sys.path.insert(0, str(Path(__file__).parent))
from data import UNITS  # noqa: E402

FONT_DIR = "/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("DV", FONT_DIR + "LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("DV-B", FONT_DIR + "LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DV-I", FONT_DIR + "LiberationSans-Italic.ttf"))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DV-B", italic="DV-I")

NAVY = colors.HexColor("#1F3A5F")
TEAL = colors.HexColor("#2C7A7B")
LIGHT = colors.HexColor("#EEF3F8")
LIGHT2 = colors.HexColor("#E8F4F4")
GRID = colors.HexColor("#B8C4D0")

S = {
    "title": ParagraphStyle("title", fontName="DV-B", fontSize=24, leading=30,
                            alignment=TA_CENTER, textColor=NAVY),
    "sub": ParagraphStyle("sub", fontName="DV", fontSize=13, leading=18,
                          alignment=TA_CENTER, textColor=colors.black),
    "note": ParagraphStyle("note", fontName="DV", fontSize=9.5, leading=13.5),
    "h_unit": ParagraphStyle("h_unit", fontName="DV-B", fontSize=17, leading=22,
                             textColor=colors.white),
    "h_lesson": ParagraphStyle("h_lesson", fontName="DV-B", fontSize=13.5, leading=17,
                               textColor=NAVY, spaceBefore=6),
    "author": ParagraphStyle("author", fontName="DV-I", fontSize=9, leading=12,
                             textColor=colors.HexColor("#555555"), spaceAfter=4),
    "h_sec": ParagraphStyle("h_sec", fontName="DV-B", fontSize=10.5, leading=14,
                            textColor=TEAL, spaceBefore=6, spaceAfter=3),
    "cell": ParagraphStyle("cell", fontName="DV", fontSize=8.6, leading=11),
    "cellb": ParagraphStyle("cellb", fontName="DV-B", fontSize=8.6, leading=11),
    "th": ParagraphStyle("th", fontName="DV-B", fontSize=8.8, leading=11,
                         textColor=colors.white),
    "toc_u": ParagraphStyle("toc_u", fontName="DV-B", fontSize=10.5, leading=14),
    "toc_l": ParagraphStyle("toc_l", fontName="DV", fontSize=9.8, leading=13),
}

PAGE_W = A4[0] - 30 * mm


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def parse(block, n):
    rows = []
    for line in block.strip().splitlines():
        parts = [p.strip() for p in line.split("|")]
        assert len(parts) == n, line
        rows.append(parts)
    return rows


def make_table(header, rows, widths, head_color, stripe):
    data = [[Paragraph(h, S["th"]) for h in header]]
    for r in rows:
        data.append([Paragraph(esc(c), S["cellb"] if i == 0 else S["cell"])
                     for i, c in enumerate(r)])
    t = Table(data, colWidths=[w * PAGE_W for w in widths], repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), head_color),
        ("GRID", (0, 0), (-1, -1), 0.4, GRID),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            style.append(("BACKGROUND", (0, i), (-1, i), stripe))
    t.setStyle(TableStyle(style))
    return t


def unit_banner(u):
    t = Table([[Paragraph(f"Unit {u['no']}: {u['theme']}", S["h_unit"])]],
              colWidths=[PAGE_W])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ]))
    return t


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("DV", 8)
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.drawString(15 * mm, 10 * mm,
                      "TS SSC Class X English - Glossary, Synonyms & Antonyms")
    canvas.drawRightString(A4[0] - 15 * mm, 10 * mm, f"Page {doc.page}")
    canvas.restoreState()


def build(out):
    story = []
    # Cover
    story += [Spacer(1, 45 * mm),
              Paragraph("Class X English", S["title"]),
              Spacer(1, 4 * mm),
              Paragraph("<i>Our World through English</i>", S["sub"]),
              Paragraph("Telangana State SSC Syllabus (SCERT Telangana)", S["sub"]),
              Spacer(1, 12 * mm),
              Paragraph("Glossary, Meanings, Synonyms &amp; Antonyms", S["title"]),
              Spacer(1, 6 * mm),
              Paragraph("All 8 Units - 24 Lessons (A, B and C Reading)", S["sub"]),
              Spacer(1, 30 * mm)]
    note = ("<b>How to use this book</b><br/>"
            "For every lesson you will find two tables:<br/>"
            "1. <b>Glossary</b>: the words and meanings exactly as given at the end of "
            "the lesson in the textbook.<br/>"
            "2. <b>Meanings, Synonyms &amp; Antonyms</b>: important words from the lesson "
            "(including the textbook glossary words and words used in the vocabulary "
            "exercises) with their meaning in the lesson, synonyms and antonyms. "
            "A dash (-) means the word has no common antonym.<br/><br/>"
            "Abbreviations: n = noun, v = verb, adj = adjective, adv = adverb, "
            "phr = phrase, phr.v = phrasal verb, n.phr = noun phrase, interj = interjection.")
    nt = Table([[Paragraph(note, S["note"])]], colWidths=[PAGE_W])
    nt.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.8, TEAL),
                            ("BACKGROUND", (0, 0), (-1, -1), LIGHT2),
                            ("LEFTPADDING", (0, 0), (-1, -1), 8),
                            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                            ("TOPPADDING", (0, 0), (-1, -1), 6),
                            ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    story += [nt, PageBreak()]

    # Contents
    story.append(Paragraph("Contents", S["title"]))
    story.append(Spacer(1, 6 * mm))
    count = 0
    for u in UNITS:
        story.append(Paragraph(f"Unit {u['no']}: {u['theme']}", S["toc_u"]))
        for l in u["lessons"]:
            count += 1
            story.append(Paragraph(
                f"&nbsp;&nbsp;&nbsp;&nbsp;{count:>2}. &nbsp;{l['part']}. Reading - "
                f"{esc(l['title'])} &nbsp;<font name='DV-B' color='#7A2E00' backColor='#FFE98A'>&nbsp;{esc(l['author'])}&nbsp;</font>",
                S["toc_l"]))
        story.append(Spacer(1, 3 * mm))
    assert count == 24, count
    story.append(PageBreak())

    # Units
    for ui, u in enumerate(UNITS):
        if ui:
            story.append(PageBreak())
        story += [unit_banner(u), Spacer(1, 3 * mm)]
        for l in u["lessons"]:
            head = [Paragraph(f"{l['part']}. Reading: {esc(l['title'])}", S["h_lesson"]),
                    Paragraph(esc(l["author"]), S["author"]),
                    Paragraph("Glossary (as given in the textbook)", S["h_sec"])]
            g = make_table(["Word", "Part of speech", "Meaning"],
                           parse(l["glossary"], 3), [0.22, 0.12, 0.66], NAVY, LIGHT)
            story.append(KeepTogether(head + [g]))
            v = make_table(["Word", "Meaning in the lesson", "Synonyms", "Antonyms"],
                           parse(l["vocab"], 4), [0.18, 0.32, 0.28, 0.22], TEAL, LIGHT2)
            story.append(KeepTogether([
                Paragraph("Meanings, Synonyms &amp; Antonyms", S["h_sec"])]) )
            story += [v, Spacer(1, 6 * mm)]

    doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm,
                            topMargin=14 * mm, bottomMargin=16 * mm,
                            title="TS SSC Class X English - Glossary, Synonyms & Antonyms",
                            author="Study material")
    doc.build(story, onFirstPage=lambda c, d: None, onLaterPages=footer)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else
          str(Path(__file__).parent / "TS_SSC_Class10_English_Glossary.pdf"))

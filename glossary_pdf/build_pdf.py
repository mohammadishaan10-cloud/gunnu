"""Build the TS SSC Class X English glossary / synonyms / antonyms PDF
(with Telugu meanings). Renders HTML with headless Chromium so Telugu
script is shaped correctly.

Usage: python3 build_pdf.py [output.pdf]
"""
import html
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from data import UNITS  # noqa: E402
from te import telugu  # noqa: E402

LIB = "/usr/share/fonts/truetype/liberation/"
FONTS = HERE / "fonts"


def esc(t):
    return html.escape(t, quote=False)


def parse(block, n):
    rows = []
    for line in block.strip().splitlines():
        parts = [p.strip() for p in line.split("|")]
        assert len(parts) == n, line
        rows.append(parts)
    return rows


CSS = f"""
@font-face {{ font-family: LS; src: url('file://{LIB}LiberationSans-Regular.ttf'); }}
@font-face {{ font-family: LS; font-weight: bold; src: url('file://{LIB}LiberationSans-Bold.ttf'); }}
@font-face {{ font-family: LS; font-style: italic; src: url('file://{LIB}LiberationSans-Italic.ttf'); }}
@font-face {{ font-family: NotoTe; src: url('file://{FONTS}/NotoSansTelugu-Regular.ttf'); }}
@font-face {{ font-family: NotoTe; font-weight: bold; src: url('file://{FONTS}/NotoSansTelugu-Bold.ttf'); }}
body {{ font-family: LS, NotoTe, sans-serif; font-size: 8.6pt; line-height: 1.28; color: #000; margin: 0; }}
.te {{ font-family: NotoTe, LS, sans-serif; font-size: 8.8pt; line-height: 1.35; color: #5A2A00; }}
.cover {{ text-align: center; padding-top: 40mm; page-break-after: always; }}
.cover h1 {{ font-size: 24pt; color: #1F3A5F; margin: 0 0 10px; }}
.cover .sub {{ font-size: 13pt; margin: 4px 0; }}
.note {{ text-align: left; border: 1px solid #2C7A7B; background: #E8F4F4; padding: 8px 10px;
        font-size: 9.5pt; line-height: 1.45; margin-top: 26mm; }}
.toc {{ page-break-after: always; }}
.toc h1 {{ text-align: center; font-size: 24pt; color: #1F3A5F; margin: 0 0 16px; }}
.toc .u {{ font-weight: bold; font-size: 10.5pt; margin: 10px 0 3px; }}
.toc .l {{ font-size: 9.8pt; margin: 2px 0 2px 22px; }}
.unit {{ page-break-before: always; background: #1F3A5F; color: #fff; font-weight: bold;
        font-size: 17pt; padding: 7px 9px; margin-bottom: 8px; }}
.unit.first {{ page-break-before: auto; }}
h2 {{ font-size: 13.5pt; color: #1F3A5F; margin: 10px 0 1px; }}
.author {{ font-style: italic; font-size: 9pt; color: #555; margin-bottom: 4px; }}
h3 {{ font-size: 10.5pt; color: #2C7A7B; margin: 7px 0 3px; break-after: avoid; }}
.lesson-head {{ break-inside: avoid; break-after: avoid; }}
table {{ width: 100%; border-collapse: collapse; margin-bottom: 4px; table-layout: fixed; }}
th {{ color: #fff; text-align: left; font-size: 8.8pt; padding: 3px 4px; border: 0.6px solid #B8C4D0; }}
td {{ border: 0.6px solid #B8C4D0; padding: 2.5px 4px; vertical-align: top; }}
tr {{ break-inside: avoid; }}
td.w {{ font-weight: bold; }}
table.g th {{ background: #1F3A5F; }}
table.g tr:nth-child(even) td {{ background: #EEF3F8; }}
table.v th {{ background: #2C7A7B; }}
table.v tr:nth-child(even) td {{ background: #E8F4F4; }}
.gap {{ height: 14px; }}

@font-face {{ font-family: LSerif; font-style: italic; src: url('file://{LIB}LiberationSerif-Italic.ttf'); }}
@font-face {{ font-family: LSerif; font-weight: bold; src: url('file://{LIB}LiberationSerif-Bold.ttf'); }}
.moti {{ height: 262mm; page-break-before: always; box-sizing: border-box; border: 2.5px solid #000;
        padding: 3px; text-align: center; color: #000; }}
.moti .frame {{ height: 100%; box-sizing: border-box; border: 0.8px solid #000; padding: 22mm 18mm 0; position: relative; }}
.moti .small {{ font-size: 10pt; letter-spacing: 3px; font-weight: bold; }}
.moti .rule {{ width: 40mm; border-top: 1.2px solid #000; margin: 6mm auto; }}
.moti .head {{ font-family: LSerif, serif; font-weight: bold; font-size: 32pt; line-height: 1.2; margin: 6mm 0 0; }}
.moti .target {{ width: 46mm; height: 46mm; margin: 12mm auto 0; border: 2px solid #000; border-radius: 50%;
               display: flex; flex-direction: column; align-items: center; justify-content: center; }}
.moti .target .n {{ font-weight: bold; font-size: 28pt; line-height: 1; }}
.moti .target .t {{ font-size: 8.5pt; letter-spacing: 3px; margin-top: 5px; }}
.moti .quote {{ margin: 14mm auto 0; max-width: 140mm; font-family: LSerif, serif; font-style: italic;
               font-size: 14pt; line-height: 1.65; }}
.moti .quote .qm {{ font-family: LSerif, serif; font-weight: bold; font-style: normal; font-size: 40pt; line-height: .6; display: block; margin-bottom: 4mm; }}
.moti .slogan {{ position: absolute; left: 18mm; right: 18mm; bottom: 22mm; border-top: 1.2px solid #000;
                border-bottom: 1.2px solid #000; padding: 5mm 0; font-weight: bold; font-size: 15pt; }}
.moti .slogan .e {{ font-family: 'Noto Color Emoji'; font-weight: normal; }}
"""

TE_MARK = "\x00te:"


def table(cls, header, widths, rows):
    cols = "".join(f'<col style="width:{w}%">' for w in widths)
    head = "".join(f"<th>{h}</th>" for h in header)
    body = []
    for r in rows:
        cells = []
        for i, c in enumerate(r):
            if c.startswith(TE_MARK):
                cells.append(f'<td class="te">{esc(c[len(TE_MARK):])}</td>')
            else:
                cells.append(f'<td class="{"w" if i == 0 else ""}">{esc(c)}</td>')
        body.append("<tr>" + "".join(cells) + "</tr>")
    return (f'<table class="{cls}"><colgroup>{cols}</colgroup><thead><tr>{head}</tr></thead>'
            f'<tbody>{"".join(body)}</tbody></table>')


def build_html():
    out = [f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>"]
    out.append("""
<div class="cover">
  <h1>Class X English</h1>
  <div class="sub"><i>Our World through English</i></div>
  <div class="sub">Telangana State SSC Syllabus (SCERT Telangana)</div>
  <div style="height:12mm"></div>
  <h1>Glossary, Meanings, Synonyms &amp; Antonyms</h1>
  <div class="sub">with Telugu meanings <span class="te" style="font-size:13pt;color:#000">(తెలుగు అర్థాలతో)</span></div>
  <div class="sub">All 8 Units - 24 Lessons (A, B and C Reading)</div>
  <div style="font-size:17pt;font-weight:bold;color:#1F3A5F;margin-top:12mm">By Ravi Teja Sunkari</div>
  <div class="note"><b>How to use this book</b><br>
  For every lesson you will find two tables:<br>
  1. <b>Glossary</b>: the words and meanings exactly as given at the end of the lesson in the
  textbook, with the Telugu meaning added.<br>
  2. <b>Meanings, Synonyms &amp; Antonyms</b>: important words from the lesson (including the
  textbook glossary words and words used in the vocabulary exercises) with their meaning in the
  lesson, Telugu meaning, synonyms and antonyms. A dash (-) means the word has no common antonym.<br><br>
  Abbreviations: n = noun, v = verb, adj = adjective, adv = adverb, phr = phrase,
  phr.v = phrasal verb, n.phr = noun phrase, interj = interjection.</div>
</div>""")

    out.append('<div class="toc"><h1>Contents</h1>')
    count = 0
    for u in UNITS:
        out.append(f'<div class="u">Unit {u["no"]}: {esc(u["theme"])}</div>')
        for l in u["lessons"]:
            count += 1
            out.append(f'<div class="l">{count}. &nbsp;{l["part"]}. Reading - {esc(l["title"])}'
                       f' - <b>{esc(l["author"])}</b></div>')
    assert count == 24
    out.append("</div>")

    n = 0
    for ui, u in enumerate(UNITS):
        out.append(f'<div class="unit{" first" if ui == 0 else ""}">'
                   f'Unit {u["no"]}: {esc(u["theme"])}</div>')
        for l in u["lessons"]:
            n += 1
            g = [[w, p, m, TE_MARK + telugu(w, n)] for w, p, m in parse(l["glossary"], 3)]
            v = [[w, m, TE_MARK + telugu(w, n), s, a] for w, m, s, a in parse(l["vocab"], 4)]
            out.append('<div class="lesson-head">'
                       f'<h2>{l["part"]}. Reading: {esc(l["title"])}</h2>'
                       f'<div class="author">{esc(l["author"])}</div>'
                       '<h3>Glossary (as given in the textbook)</h3></div>')
            out.append(table("g", ["Word", "Part of speech", "Meaning", "Telugu meaning"],
                             [17, 9, 46, 28], g))
            out.append('<h3>Meanings, Synonyms &amp; Antonyms</h3>')
            out.append(table("v", ["Word", "Meaning in the lesson", "Telugu meaning",
                                   "Synonyms", "Antonyms"], [14, 24, 22, 22, 18], v))
            out.append('<div class="gap"></div>')
    out.append('''
<div class="moti"><div class="frame">
  <div class="small">A MESSAGE FOR EVERY CLASS X STUDENT</div>
  <div class="rule"></div>
  <div class="head">Dream Big.<br>Study Smart.</div>
  <div class="target"><div class="n">100/100</div><div class="t">MY TARGET</div></div>
  <div class="quote"><span class="qm">&ldquo;</span>
    Dream big, study smart, write with confidence, and let your results speak louder than your words.
    Class 10 is not just an exam; it&rsquo;s an opportunity to prove your potential.
    Aim for 100/100, because excellence begins with the belief that you can achieve it!&rdquo;
  </div>
  <div class="slogan">One Goal. One Dream. 100/100. No Excuses. <span class="e">&#128218;&#127942;</span></div>
</div></div>''')
    out.append("</body></html>")
    return "".join(out)


def build(pdf_path):
    html_path = HERE / "_build.html"
    html_path.write_text(build_html(), encoding="utf-8")
    footer = ("<div style='font-family:Liberation Sans,sans-serif;font-size:8px;color:#666;"
              "width:100%;padding:0 15mm;display:flex;justify-content:space-between'>"
              "<span>TS SSC Class X English - Glossary, Synonyms &amp; Antonyms "
              "(with Telugu meanings)</span>"
              "<span>Page <span class='pageNumber'></span></span></div>")
    try:
        subprocess.run(["node", str(HERE / "html_to_pdf.js"), str(html_path),
                        str(Path(pdf_path).resolve()), footer], check=True)
    finally:
        html_path.unlink(missing_ok=True)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else HERE / "TS_SSC_Class10_English_Glossary.pdf")

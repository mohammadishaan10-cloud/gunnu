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
.moti {{ position: relative; height: 262mm; overflow: hidden; page-break-after: always; border-radius: 14px;
        background: linear-gradient(160deg, #0F1C3F 0%, #1F3A5F 45%, #4B2A7B 100%); color: #fff;
        text-align: center; font-family: LS, sans-serif; }}
.moti .blob {{ position: absolute; border-radius: 50%; }}
.moti .b1 {{ width: 120mm; height: 120mm; top: -40mm; right: -40mm;
            background: radial-gradient(circle, rgba(255,200,60,0.35), rgba(255,200,60,0) 70%); }}
.moti .b2 {{ width: 140mm; height: 140mm; bottom: -60mm; left: -50mm;
            background: radial-gradient(circle, rgba(64,196,200,0.30), rgba(64,196,200,0) 70%); }}
.moti .stars {{ position: absolute; inset: 0; background-image:
            radial-gradient(1.2px 1.2px at 12% 18%, #fff 50%, transparent 51%),
            radial-gradient(1px 1px at 82% 12%, #fff 50%, transparent 51%),
            radial-gradient(1.4px 1.4px at 68% 32%, #ffe08a 50%, transparent 51%),
            radial-gradient(1px 1px at 22% 46%, #fff 50%, transparent 51%),
            radial-gradient(1.3px 1.3px at 90% 58%, #ffe08a 50%, transparent 51%),
            radial-gradient(1px 1px at 8% 76%, #fff 50%, transparent 51%),
            radial-gradient(1.2px 1.2px at 55% 88%, #fff 50%, transparent 51%),
            radial-gradient(1px 1px at 38% 8%, #ffe08a 50%, transparent 51%); opacity: .8; }}
.moti .inner {{ position: relative; padding: 16mm 16mm 0; }}
.moti .pill {{ display: inline-block; padding: 5px 16px; border: 1.5px solid #F6C744; border-radius: 30px;
              color: #F6C744; font-weight: bold; font-size: 10pt; letter-spacing: 2px; }}
.moti .head {{ font-weight: bold; font-size: 34pt; line-height: 1.12; margin: 9mm 0 0; }}
.moti .head span {{ color: #F6C744; }}
.moti .badge {{ width: 58mm; height: 58mm; margin: 9mm auto 0; border-radius: 50%;
               background: radial-gradient(circle at 35% 30%, #FFE38A, #F6C744 45%, #C98A0B 100%);
               box-shadow: 0 0 0 5px rgba(246,199,68,.25), 0 0 0 11px rgba(246,199,68,.10);
               display: flex; flex-direction: column; align-items: center; justify-content: center; color: #3A2400; }}
.moti .badge .n {{ font-weight: bold; font-size: 36pt; line-height: 1; }}
.moti .badge .t {{ font-weight: bold; font-size: 9pt; letter-spacing: 3px; margin-top: 4px; }}
.moti .quote {{ position: relative; margin: 11mm auto 0; max-width: 150mm; padding: 9mm 11mm 8mm;
               background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.22); border-radius: 12px;
               font-family: LSerif, serif; font-style: italic; font-size: 14.5pt; line-height: 1.55; }}
.moti .quote .qm {{ position: absolute; top: -9mm; left: 50%; transform: translateX(-50%);
                   font-family: LSerif, serif; font-weight: bold; font-style: normal; font-size: 54pt; color: #F6C744; line-height: 1; }}
.moti .quote b {{ color: #F6C744; font-style: italic; }}
.moti .chips {{ margin-top: 9mm; }}
.moti .chip {{ display: inline-block; margin: 0 3px 6px; padding: 5px 12px; border-radius: 20px;
              background: rgba(64,196,200,0.18); border: 1px solid rgba(64,196,200,0.6); font-size: 9.5pt; font-weight: bold; }}
.moti .slogan {{ position: absolute; left: 0; right: 0; bottom: 0; padding: 9mm 10mm 10mm;
                background: linear-gradient(90deg, #C98A0B, #F6C744, #C98A0B); color: #2A1A00;
                font-weight: bold; font-size: 17pt; letter-spacing: .5px; }}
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

    out.append('''
<div class="moti">
  <div class="blob b1"></div><div class="blob b2"></div><div class="stars"></div>
  <div class="inner">
    <div class="pill">A MESSAGE FOR EVERY CLASS X STUDENT</div>
    <div class="head">Dream Big.<br><span>Study Smart.</span></div>
    <div class="badge"><div class="n">100/100</div><div class="t">MY TARGET</div></div>
    <div class="quote"><div class="qm">&ldquo;</div>
      <b>Dream big, study smart, write with confidence,</b> and let your results speak louder than your words.
      Class 10 is not just an exam; it&rsquo;s an opportunity to prove your potential.
      <b>Aim for 100/100,</b> because excellence begins with the belief that you can achieve it!&rdquo;
    </div>
    <div class="chips"><span class="chip">Dream Big</span><span class="chip">Study Smart</span><span class="chip">Write with Confidence</span><span class="chip">Let Results Speak</span></div>
  </div>
  <div class="slogan">One Goal. One Dream. 100/100. No Excuses. <span class="e">&#128218;&#127942;</span></div>
</div>''')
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

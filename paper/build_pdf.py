#!/usr/bin/env python3
"""Render paper/paper.md to paper/preprint.pdf with reportlab (no LaTeX, no pandoc), two-column layout in the style
of security-venue papers (title block full width, body in two columns).

Markdown handled: '# ' title, '## '/'### '/'#### ' headings, paragraphs, '- ' bullets, '1. ' lists, pipe tables,
'![Figure N. caption](figures/file.png)' figures (placed where they appear, column width), inline **bold**, *italic*,
`code`, ^superscript. A paragraph starting '**Table N.**' is kept with the table that follows it.
The front matter between the title and '## Abstract' supplies author, affiliation and date lines.
Run with the system python3 (needs reportlab and Pillow)."""
import os, re
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, NextPageTemplate, FrameBreak, Paragraph, Spacer,
                                Table, TableStyle, Image, KeepTogether, CondPageBreak)
from PIL import Image as PILImage

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "paper", "paper.md")
OUT = os.path.join(ROOT, "paper", "preprint.pdf")
PAPER = os.path.join(ROOT, "paper")
SHORT = "How fast do new cryptosystems break? Base rates from ten open competitions"
PAGE_W, PAGE_H = letter
M = 0.75 * inch
GUT = 0.25 * inch
CW = (PAGE_W - 2 * M - GUT) / 2          # column width
TITLE_H = 1.55 * inch
GRAY = HexColor("#888888"); RULE = HexColor("#b0b8d8")

S = {
    "pre": ParagraphStyle("pre", fontName="Times-Italic", fontSize=8, leading=10, alignment=TA_CENTER),
    "title": ParagraphStyle("t", fontName="Times-Bold", fontSize=16.5, leading=20, alignment=TA_CENTER, spaceAfter=6),
    "author": ParagraphStyle("a", fontName="Times-Roman", fontSize=10.5, leading=13, alignment=TA_CENTER),
    "absh": ParagraphStyle("ah", fontName="Times-Bold", fontSize=10.5, leading=13, alignment=TA_CENTER, spaceAfter=3),
    "abs": ParagraphStyle("ab", fontName="Times-Italic", fontSize=9.2, leading=11.2, alignment=TA_JUSTIFY, spaceAfter=4),
    "kw": ParagraphStyle("kw", fontName="Times-Roman", fontSize=8.5, leading=10.5, alignment=TA_JUSTIFY, spaceAfter=6),
    "h1": ParagraphStyle("h1", fontName="Times-Bold", fontSize=11.5, leading=14, spaceBefore=9, spaceAfter=4),
    "h2": ParagraphStyle("h2", fontName="Times-Bold", fontSize=10, leading=12.5, spaceBefore=6, spaceAfter=2),
    "h3": ParagraphStyle("h3", fontName="Times-BoldItalic", fontSize=9.5, leading=12, spaceBefore=4, spaceAfter=1),
    "body": ParagraphStyle("b", fontName="Times-Roman", fontSize=9.5, leading=11.6, alignment=TA_JUSTIFY, spaceAfter=4.5),
    "bullet": ParagraphStyle("bl", fontName="Times-Roman", fontSize=9.5, leading=11.6, alignment=TA_JUSTIFY,
                             leftIndent=11, bulletIndent=2, spaceAfter=2),
    "cap": ParagraphStyle("c", fontName="Times-Roman", fontSize=8.3, leading=10, alignment=TA_JUSTIFY, spaceAfter=7),
    "tcap": ParagraphStyle("tc", fontName="Times-Roman", fontSize=8.3, leading=10, alignment=TA_JUSTIFY, spaceAfter=3),
    "cell": ParagraphStyle("ce", fontName="Times-Roman", fontSize=7.3, leading=8.6, alignment=TA_LEFT),
    "cellh": ParagraphStyle("ch", fontName="Times-Bold", fontSize=7.3, leading=8.6, alignment=TA_LEFT),
    "ref": ParagraphStyle("r", fontName="Times-Roman", fontSize=7.8, leading=9.3, alignment=TA_LEFT,
                          leftIndent=10, firstLineIndent=-10, spaceAfter=1.5),
}


def inline(t):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"`([^`]+)`", r'<font face="Courier" size="7.6">\1</font>', t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<i>\1</i>", t)
    t = re.sub(r"\^(\{[^}]+\}|[\w−\-\.]+)", lambda m: "<super>" + m.group(1).strip("{}") + "</super>", t)
    t = t.replace("⁻", "<super>−</super>")
    return t


def deco(c, d, first):
    c.saveState(); c.setFont("Times-Roman", 8); c.setFillColor(GRAY)
    c.drawCentredString(PAGE_W / 2, 0.45 * inch, str(c.getPageNumber()))
    if not first:
        c.setFont("Times-Italic", 7.5)
        c.drawString(M, PAGE_H - 0.5 * inch, SHORT)
        c.drawRightString(PAGE_W - M, PAGE_H - 0.5 * inch, "Preprint")
        c.setStrokeColor(RULE); c.setLineWidth(0.3)
        c.line(M, PAGE_H - 0.54 * inch, PAGE_W - M, PAGE_H - 0.54 * inch)
    c.restoreState()


def figure(path, cap):
    p = os.path.join(PAPER, path)
    if not os.path.exists(p):
        return [Paragraph(f"[missing figure {inline(path)}]", S["cap"])]
    im = PILImage.open(p); asp = im.size[1] / im.size[0]
    w = CW; h = w * asp
    if h > 4.2 * inch:
        h = 4.2 * inch; w = h / asp
    m = re.match(r"(Figure \d+\.)\s*(.*)", cap)
    capt = f"<b>{m.group(1)}</b> {inline(m.group(2))}" if m else inline(cap)
    return [KeepTogether([Spacer(1, 3), Image(p, width=w, height=h, hAlign="CENTER"), Spacer(1, 2), Paragraph(capt, S["cap"])])]


def table(lines):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines if not re.match(r"^\s*\|?\s*:?-{2,}", l)]
    if not rows:
        return None
    ncol = max(len(r) for r in rows)
    rows = [r + [""] * (ncol - len(r)) for r in rows]
    # widths: every column at least as wide as its longest unbreakable word; the rest shared by content length
    from reportlab.pdfbase.pdfmetrics import stringWidth
    clean = lambda s: re.sub(r"[*`]", "", s)
    pad = 5.5
    minw = [max(max((stringWidth(w, "Times-Bold" if j == 0 else "Times-Roman", 7.3) for w in clean(r[i]).split()), default=0)
                for j, r in enumerate(rows)) + pad for i in range(ncol)]
    natw = [max(stringWidth(clean(r[i]), "Times-Bold" if j == 0 else "Times-Roman", 7.3) for j, r in enumerate(rows)) + pad
            for i in range(ncol)]
    if sum(minw) >= CW:
        widths = [CW * m / sum(minw) for m in minw]
    elif sum(natw) <= CW:
        widths = [n + (CW - sum(natw)) * n / sum(natw) for n in natw]
    else:
        extra = CW - sum(minw)
        want = [max(n - m, 0) for n, m in zip(natw, minw)]
        widths = [m + extra * w / sum(want) for m, w in zip(minw, want)]
    data = [[Paragraph(inline(c), S["cellh"]) for c in rows[0]]] + [[Paragraph(inline(c), S["cell"]) for c in r] for r in rows[1:]]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), HexColor("#e8eaf6")), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LINEABOVE", (0, 0), (-1, 0), 0.6, HexColor("#444444")), ("LINEBELOW", (0, 0), (-1, 0), 0.4, RULE),
                           ("LINEBELOW", (0, -1), (-1, -1), 0.6, HexColor("#444444")),
                           ("TOPPADDING", (0, 0), (-1, -1), 1.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5),
                           ("LEFTPADDING", (0, 0), (-1, -1), 2.5), ("RIGHTPADDING", (0, 0), (-1, -1), 2.5),
                           ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, HexColor("#f7f7fa")])]))
    return t


def build():
    md = open(SRC).read().splitlines()
    title = next(l[2:].strip() for l in md if l.startswith("# "))
    fm = []
    i = next(k for k, l in enumerate(md) if l.startswith("# ")) + 1
    while not md[i].startswith("## "):
        if md[i].strip():
            fm.append(md[i].strip())
        i += 1
    head = [Paragraph("Preprint — not yet peer reviewed", S["pre"]), Spacer(1, 4),
            Paragraph(inline(title).replace("? ", "?<br/>", 1), S["title"])]   # a question title breaks after the question
    head += [Paragraph(inline(l), S["author"]) for l in fm]
    story = head + [NextPageTemplate("later"), FrameBreak()]
    in_abs = in_refs = False
    pending_cap = None
    while i < len(md):
        line = md[i]
        if line.startswith("## "):
            txt = line[3:].strip()
            in_abs = txt.startswith("Abstract")
            in_refs = txt.startswith("References")
            story.append(CondPageBreak(0.9 * inch))
            story.append(Paragraph(inline(txt), S["absh"] if in_abs else S["h1"])); i += 1; continue
        if line.startswith("### "):
            story.append(CondPageBreak(0.7 * inch))
            story.append(Paragraph(inline(line[4:].strip()), S["h2"])); i += 1; continue
        if line.startswith("#### "):
            story.append(Paragraph(inline(line[5:].strip()), S["h3"])); i += 1; continue
        m = re.match(r"^!\[(.*)\]\((.*)\)\s*$", line.strip())
        if m:
            story += figure(m.group(2), m.group(1)); i += 1; continue
        if line.strip().startswith("|"):
            j = i
            while j < len(md) and md[j].strip().startswith("|"):
                j += 1
            t = table(md[i:j])
            if t is not None:
                if pending_cap is not None:
                    story.append(KeepTogether([pending_cap, t])) if len(md[i:j]) <= 20 else story.extend([pending_cap, t])
                    pending_cap = None
                else:
                    story.append(t)
                story.append(Spacer(1, 6))
            i = j; continue
        if line.strip() == "":   # blank lines must not flush a pending table caption
            i += 1; continue
        if pending_cap is not None:
            story.append(pending_cap); pending_cap = None
        if re.match(r"^\s*[-*] ", line) or re.match(r"^\s*\d+\. ", line):
            num = re.match(r"^\s*(\d+)\. ", line)
            txt = re.sub(r"^\s*([-*]|\d+\.)\s+", "", line)
            if in_refs:
                story.append(Paragraph(inline(txt), S["ref"]))
            else:
                story.append(Paragraph(inline(txt), S["bullet"], bulletText=(num.group(1) + "." if num else "•")))
            i += 1; continue
        if line.strip() == "":
            i += 1; continue
        j = i; buf = []
        while j < len(md) and md[j].strip() != "" and not md[j].startswith("#") and not md[j].strip().startswith("|") \
                and not md[j].strip().startswith("![") and not re.match(r"^\s*([-*]|\d+\.)\s+", md[j]):
            buf.append(md[j].strip()); j += 1
        txt = " ".join(buf)
        if in_abs:
            story.append(Paragraph(inline(txt), S["kw"] if txt.startswith("**Keywords") else S["abs"]))
        elif in_refs:
            story.append(Paragraph(inline(txt), S["ref"]))
        elif re.match(r"^\*\*Table \d+\.\*\*", txt):
            pending_cap = Paragraph(inline(txt), S["tcap"])
        else:
            story.append(Paragraph(inline(txt), S["body"]))
        i = j
    if pending_cap is not None:
        story.append(pending_cap)
    doc = BaseDocTemplate(OUT, pagesize=letter, leftMargin=M, rightMargin=M, topMargin=0.7 * inch, bottomMargin=0.7 * inch,
                          title=title, author="Karan Prasad")
    top = PAGE_H - 0.7 * inch
    body_h = PAGE_H - 1.4 * inch
    f_title = Frame(M, top - TITLE_H, PAGE_W - 2 * M, TITLE_H, id="title", showBoundary=0)
    f1l = Frame(M, 0.7 * inch, CW, body_h - TITLE_H - 4, id="l1")
    f1r = Frame(M + CW + GUT, 0.7 * inch, CW, body_h - TITLE_H - 4, id="r1")
    fl = Frame(M, 0.7 * inch, CW, body_h, id="l")
    fr = Frame(M + CW + GUT, 0.7 * inch, CW, body_h, id="r")
    doc.addPageTemplates([PageTemplate(id="first", frames=[f_title, f1l, f1r], onPage=lambda c, d: deco(c, d, True)),
                          PageTemplate(id="later", frames=[fl, fr], onPage=lambda c, d: deco(c, d, False))])
    doc.build(story)
    print("PDF:", OUT)


if __name__ == "__main__":
    build()

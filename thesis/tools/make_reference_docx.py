"""Make thesis/templates/reference.docx: the Word file that gives pandoc its styles.

It starts from the default reference file of pandoc and sets the rules of the MSc thesis template
(file "TEMPLATE ... ΔΙΩΝΗ.docx" and the MSc template in "0 - Templates and Examples to Follow"):

  - A4 paper, margins 3 cm on each side, header and footer 2.5 cm from the paper edge
  - body text 10 pt, single line spacing, 3 pt after each paragraph
  - the first paragraph of a section has no first-line indent; the next paragraphs have one
  - headings in Arial Black, not bold: level 1 at 12 pt, level 2 at 11 pt, level 3 at 10 pt,
    18 pt before and 6 pt after
  - captions of figures and tables: Arial bold 9 pt, left
  - header (Arial 8 pt): "MSc Thesis" on the left, the name of the student on the right
  - footer (Arial 8 pt): the thesis title on the left, the page number on the right

The body font is Times New Roman. The template does not name it; this is what its own text uses.
A person must check the result one time in Word (Day 2 of the plan).

Usage (from the workspace root):
    coded_project/secreqgen/.venv/bin/python thesis/tools/make_reference_docx.py
"""

from __future__ import annotations

import subprocess
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

THESIS = Path(__file__).resolve().parents[1]
OUT = THESIS / "templates" / "reference.docx"

STUDENT = "Georgios Georgopoulos"
TITLE = "Automated Generation of Security Requirements and Threat Modelling using RAG and LLMs in the SSDLC"
BODY_FONT = "Times New Roman"
TEXT_WIDTH_CM = 21.0 - 3.0 - 3.0


def set_font(style, name: str, size: float, bold: bool | None = None, color_black: bool = True) -> None:
    style.font.name = name
    style.font.size = Pt(size)
    if bold is not None:
        style.font.bold = bold
    if color_black:
        style.font.color.rgb = RGBColor(0, 0, 0)
    rpr = style.element.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = OxmlElement("w:rFonts")
        rpr.append(fonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        fonts.set(qn(attr), name)
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        if fonts.get(qn(attr)) is not None:
            del fonts.attrib[qn(attr)]


def para(style, before: float, after: float, first_line_cm: float | None = None, keep_next: bool | None = None) -> None:
    pf = style.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    if first_line_cm is not None:
        pf.first_line_indent = Cm(first_line_cm)
    if keep_next is not None:
        pf.keep_with_next = keep_next


def add_field(run, instruction: str) -> None:
    for kind, text in (("begin", None), (None, instruction), ("end", None)):
        if kind:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), kind)
        else:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = text
        run._r.append(el)


def header_footer_line(paragraph, left: str, right: str | None, page_field: bool) -> None:
    for run in list(paragraph.runs):
        run._r.getparent().remove(run._r)
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
    paragraph.paragraph_format.tab_stops.add_tab_stop(Cm(TEXT_WIDTH_CM), WD_TAB_ALIGNMENT.RIGHT)
    run = paragraph.add_run(left + "\t" + (right or ""))
    run.font.name = "Arial"
    run.font.size = Pt(8)
    if page_field:
        r2 = paragraph.add_run()
        r2.font.name = "Arial"
        r2.font.size = Pt(8)
        add_field(r2, "PAGE")


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("wb") as fh:
        subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"], stdout=fh, check=True)
    doc = Document(str(OUT))
    names = {s.name for s in doc.styles}

    def style(name: str):
        return doc.styles[name] if name in names else None

    for sec in doc.sections:
        sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
        sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Cm(3.0)
        sec.header_distance = sec.footer_distance = Cm(2.5)
        header_footer_line(sec.header.paragraphs[0], "MSc Thesis", STUDENT, page_field=False)
        header_footer_line(sec.footer.paragraphs[0], TITLE, None, page_field=True)

    set_font(style("Normal"), BODY_FONT, 10)
    para(style("Normal"), 0, 3)
    for name, indent in (("Body Text", 0.5), ("First Paragraph", 0.0), ("Compact", 0.0), ("Block Text", 0.0), ("Bibliography", 0.0)):
        st = style(name)
        if st is not None:
            set_font(st, BODY_FONT, 10)
            para(st, 0, 3, first_line_cm=indent)
    for level, size in ((1, 12), (2, 11), (3, 10)):
        st = style(f"Heading {level}")
        set_font(st, "Arial Black", size, bold=False)
        st.font.italic = False
        para(st, 18, 6, first_line_cm=0.0, keep_next=True)
    for name in ("Image Caption", "Table Caption", "Caption"):
        st = style(name)
        if st is not None:
            set_font(st, "Arial", 9, bold=True)
            st.font.italic = False
            para(st, 3, 6, first_line_cm=0.0)
            st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for name in ("Title",):
        st = style(name)
        if st is not None:
            set_font(st, "Arial Black", 14, bold=False)
    doc.save(str(OUT))

    # Read the file back and report what a later check needs.
    doc = Document(str(OUT))
    sec = doc.sections[0]
    print(f"written: {OUT.relative_to(THESIS.parent)}")
    print(f"  page {sec.page_width.cm:.1f} x {sec.page_height.cm:.1f} cm, margins {sec.left_margin.cm:.1f} cm, header distance {sec.header_distance.cm:.1f} cm")
    for name in ("Normal", "Body Text", "First Paragraph", "Heading 1", "Heading 2", "Heading 3", "Image Caption", "Table Caption"):
        if name in {s.name for s in doc.styles}:
            st = doc.styles[name]
            pf = st.paragraph_format
            print(f"  {name:16s} {st.font.name}, {st.font.size.pt if st.font.size else '-'} pt, bold={st.font.bold}, "
                  f"before {pf.space_before.pt if pf.space_before is not None else '-'}, after {pf.space_after.pt if pf.space_after is not None else '-'}, "
                  f"first line {round(pf.first_line_indent.cm, 2) if pf.first_line_indent is not None else '-'} cm")
        else:
            print(f"  {name:16s} NOT IN THE FILE")


if __name__ == "__main__":
    main()

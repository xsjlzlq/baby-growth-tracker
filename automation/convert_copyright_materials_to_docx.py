from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt


REPO_ROOT = Path(__file__).resolve().parents[1]
MATERIALS_DIR = REPO_ROOT / "copyright-materials"
IMAGES_DIR = MATERIALS_DIR / "images"

USER_MANUAL_TEX = MATERIALS_DIR / "宝宝成长管理系统软件用户手册.tex"
SOURCE_TEX = MATERIALS_DIR / "宝宝成长管理系统软件源程序.tex"

USER_MANUAL_DOCX = MATERIALS_DIR / "宝宝成长管理系统软件用户手册.docx"
SOURCE_DOCX = MATERIALS_DIR / "宝宝成长管理系统软件源程序.docx"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def set_run_font(run, latin: str = "Calibri", east_asia: str = "宋体", size: float | None = None, bold: bool | None = None):
    run.font.name = latin
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    run._element.rPr.rFonts.set(qn("w:eastAsia"), east_asia)


def set_paragraph_cjk(paragraph, latin: str = "Calibri", east_asia: str = "宋体", size: float | None = None):
    for run in paragraph.runs:
        set_run_font(run, latin=latin, east_asia=east_asia, size=size)


def ensure_page_number_footer(section):
    footer = section.footer
    paragraph = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run()
    set_run_font(run, size=10)

    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")

    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_end)


def configure_document(document: Document):
    section = document.sections[0]
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)
    ensure_page_number_footer(section)

    styles = document.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")

    for style_name, size in [("Heading 1", 16), ("Heading 2", 14), ("Heading 3", 12)]:
      style = styles[style_name]
      style.font.name = "Calibri"
      style.font.bold = True
      style.font.size = Pt(size)
      style._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")


def strip_latex_commands(text: str) -> str:
    text = re.sub(r"\\vspace\{[^{}]*\}", "", text)
    text = text.replace(r"\qquad", "  ")
    text = text.replace(r"\quad", " ")
    text = text.replace(r"\%", "%")
    text = text.replace(r"\_", "_")
    text = text.replace(r"\\", "\n")
    text = re.sub(r"\\textbf\{([^{}]*)\}", r"\1", text)
    text = re.sub(r"\\Large\b|\\large\b|\\LARGE\b|\\bfseries\b", "", text)
    text = re.sub(r"\\pageref\{[^{}]+\}", "", text)
    text = re.sub(r"\\thepage", "", text)
    text = re.sub(r"\\[A-Za-z]+\*?(?:\[[^\]]*\])?\{([^{}]*)\}", r"\1", text)
    text = re.sub(r"\\[A-Za-z]+\*?(?:\[[^\]]*\])?", "", text)
    text = text.replace("{", "").replace("}", "")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_document_body(tex: str) -> list[str]:
    body_match = re.search(r"\\begin\{document\}(.*)\\end\{document\}", tex, re.S)
    if not body_match:
        raise ValueError("Could not find LaTeX document body")
    return body_match.group(1).splitlines()


def add_centered_paragraph(document: Document, text: str, size: float = 12, bold: bool = False):
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run(text)
    set_run_font(run, size=size, bold=bold)


def add_center_block(document: Document, lines: list[str]):
    wrote = False
    for idx, center_line in enumerate(lines):
        text = strip_latex_commands(center_line)
        if text:
            add_centered_paragraph(document, text, size=16 if idx == 0 else 11, bold=(idx == 0))
            wrote = True
    if wrote:
        document.add_paragraph()


def split_items(line: str) -> Iterable[str]:
    parts = re.split(r"\\item", line)
    for part in parts[1:]:
        value = strip_latex_commands(part)
        if value:
            yield value


def flush_paragraph_buffer(document: Document, buffer: list[str]):
    if not buffer:
        return
    text = strip_latex_commands(" ".join(buffer))
    buffer.clear()
    if not text:
        return
    paragraph = document.add_paragraph(text)
    paragraph.paragraph_format.first_line_indent = Inches(0.25)
    set_paragraph_cjk(paragraph)


def convert_user_manual():
    tex = read_text(USER_MANUAL_TEX)
    lines = extract_document_body(tex)

    document = Document()
    configure_document(document)

    paragraph_buffer: list[str] = []
    in_center = False
    center_lines: list[str] = []
    in_itemize = False
    in_enumerate = False
    list_number = 0

    for raw_line in lines:
        line = raw_line.strip()

        if line.startswith(r"\begin{center}"):
            flush_paragraph_buffer(document, paragraph_buffer)
            in_center = True
            center_lines = []
            remainder = line.replace(r"\begin{center}", "", 1).strip()
            if remainder:
                center_lines.append(remainder)
            continue

        if in_center:
            if r"\end{center}" in line:
                before_end = line.replace(r"\end{center}", "").strip()
                if before_end:
                    center_lines.append(before_end)
                for idx, center_line in enumerate(center_lines):
                    text = strip_latex_commands(center_line)
                    if text:
                        add_centered_paragraph(
                            document,
                            text,
                            size=16 if idx == 0 else 11,
                            bold=(idx == 0),
                        )
                document.add_paragraph()
                in_center = False
                center_lines = []
            else:
                center_lines.append(line)
            continue

        if not line:
            flush_paragraph_buffer(document, paragraph_buffer)
            continue

        if line.startswith(r"\section{"):
            flush_paragraph_buffer(document, paragraph_buffer)
            document.add_heading(strip_latex_commands(line), level=1)
            continue

        if line.startswith(r"\subsection{"):
            flush_paragraph_buffer(document, paragraph_buffer)
            document.add_heading(strip_latex_commands(line), level=2)
            continue

        if line.startswith(r"\subsubsection{"):
            flush_paragraph_buffer(document, paragraph_buffer)
            document.add_heading(strip_latex_commands(line), level=3)
            continue

        if line.startswith(r"\begin{itemize}"):
            flush_paragraph_buffer(document, paragraph_buffer)
            in_itemize = True
            continue

        if line.startswith(r"\begin{enumerate}"):
            flush_paragraph_buffer(document, paragraph_buffer)
            in_enumerate = True
            list_number = 0
            continue

        if line.startswith(r"\end{itemize}"):
            in_itemize = False
            continue

        if line.startswith(r"\end{enumerate}"):
            in_enumerate = False
            list_number = 0
            continue

        screenshot_match = re.match(r"\\screenshot\{([^}]*)\}\{([^}]*)\}", line)
        if screenshot_match:
            flush_paragraph_buffer(document, paragraph_buffer)
            image_name, caption = screenshot_match.groups()
            image_path = IMAGES_DIR / image_name
            if image_path.exists():
                document.add_picture(str(image_path), width=Inches(5.6))
                pic_paragraph = document.paragraphs[-1]
                pic_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            caption_paragraph = document.add_paragraph(strip_latex_commands(caption))
            caption_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            set_paragraph_cjk(caption_paragraph, size=10)
            continue

        if r"\item" in line and (in_itemize or in_enumerate):
            flush_paragraph_buffer(document, paragraph_buffer)
            for item_text in split_items(line):
                if in_enumerate:
                    list_number += 1
                    paragraph = document.add_paragraph(style="List Number")
                    paragraph.add_run(item_text)
                else:
                    paragraph = document.add_paragraph(style="List Bullet")
                    paragraph.add_run(item_text)
                set_paragraph_cjk(paragraph)
            continue

        paragraph_buffer.append(line)

    flush_paragraph_buffer(document, paragraph_buffer)
    document.save(USER_MANUAL_DOCX)


def convert_source_program():
    tex = read_text(SOURCE_TEX)
    lines = extract_document_body(tex)

    document = Document()
    configure_document(document)

    index = 0
    while index < len(lines):
        line = lines[index].rstrip("\n")
        stripped = line.strip()

        if not stripped:
            index += 1
            continue

        if stripped == r"\newpage":
            document.add_page_break()
            index += 1
            continue

        if stripped.startswith(r"\begin{center}") and r"\end{center}" in stripped:
            inline_content = stripped.replace(r"\begin{center}", "", 1).replace(r"\end{center}", "").strip()
            add_center_block(document, [inline_content])
            index += 1
            continue

        if stripped.startswith(r"\begin{center}"):
            center_lines: list[str] = []
            remainder = stripped.replace(r"\begin{center}", "", 1).strip()
            if remainder:
                center_lines.append(remainder)
            index += 1
            while index < len(lines) and r"\end{center}" not in lines[index]:
                center_lines.append(lines[index].strip())
                index += 1
            if index < len(lines):
                before_end = lines[index].replace(r"\end{center}", "").strip()
                if before_end:
                    center_lines.append(before_end)
            add_center_block(document, center_lines)
            index += 1
            continue

        if stripped.startswith(r"\begin{Verbatim}"):
            index += 1
            while index < len(lines):
                code_line = lines[index].rstrip("\n")
                if r"\end{Verbatim}" in code_line:
                    code_line = code_line.replace(r"\end{Verbatim}", "").rstrip()
                    if code_line:
                        paragraph = document.add_paragraph()
                        paragraph.paragraph_format.space_after = Pt(0)
                        run = paragraph.add_run(code_line)
                        set_run_font(run, latin="Consolas", east_asia="等线", size=8.5)
                    break
                paragraph = document.add_paragraph()
                paragraph.paragraph_format.space_after = Pt(0)
                run = paragraph.add_run(code_line)
                set_run_font(run, latin="Consolas", east_asia="等线", size=8.5)
                index += 1
            index += 1
            continue

        paragraph = document.add_paragraph(strip_latex_commands(stripped))
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_paragraph_cjk(paragraph, size=11)
        index += 1

    document.save(SOURCE_DOCX)


def main():
    convert_user_manual()
    convert_source_program()
    print(f"Created: {USER_MANUAL_DOCX}")
    print(f"Created: {SOURCE_DOCX}")


if __name__ == "__main__":
    main()

"""Markdown / Excel exporters."""

from pathlib import Path

from openpyxl import load_workbook

from scicomm_studio.export.excel import write_excel
from scicomm_studio.export.markdown import render_markdown, write_markdown


def test_render_markdown_contains_sections(sample_pkg):
    md = render_markdown(sample_pkg)
    assert "编辑简报" in md
    assert "附注释科普书单" in md
    assert "短视频拍摄包" in md
    assert sample_pkg.topic in md


def test_write_markdown(tmp_path: Path, sample_pkg):
    path = write_markdown(sample_pkg, tmp_path / "package.md")
    text = path.read_text(encoding="utf-8")
    assert text.startswith("# 科普工坊")


def test_write_excel_sheets(tmp_path: Path, sample_pkg):
    path = write_excel(sample_pkg, tmp_path / "package.xlsx")
    wb = load_workbook(path)
    assert wb.sheetnames == ["科普书单", "编辑简报", "短视频分镜"]
    books = wb["科普书单"]
    # header + at least one book row
    assert books.cell(1, 2).value == "书名"
    assert books.cell(2, 2).value  # first book title

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from check_pages import check_docs, check_page, read_front_matter  # noqa: E402

DOCS = Path(__file__).resolve().parent.parent / "docs"


def write(tmp_path: Path, text: str) -> Path:
    page = tmp_path / "page.md"
    page.write_text(text, encoding="utf-8")
    return page


def test_reads_front_matter():
    assert read_front_matter("---\ntitle: Home\nstatus: draft\n---\n# Home\n") == {
        "title": "Home",
        "status": "draft",
    }


def test_no_front_matter_returns_none():
    assert read_front_matter("# Home\n") is None


def test_unclosed_front_matter_returns_none():
    assert read_front_matter("---\ntitle: Home\n# Home\n") is None


def test_good_page_has_no_problems(tmp_path):
    assert check_page(write(tmp_path, "---\ntitle: Home\nstatus: tried\n---\n")) == []


def test_missing_status_is_a_problem(tmp_path):
    problems = check_page(write(tmp_path, "---\ntitle: Home\n---\n"))
    assert len(problems) == 1
    assert "status" in problems[0]


def test_unknown_status_is_a_problem(tmp_path):
    problems = check_page(write(tmp_path, "---\ntitle: Home\nstatus: done\n---\n"))
    assert len(problems) == 1
    assert "done" in problems[0]


def test_page_without_front_matter_is_a_problem(tmp_path):
    problems = check_page(write(tmp_path, "# Home\n"))
    assert len(problems) == 1
    assert "no front matter" in problems[0]


def test_real_docs_pass():
    assert check_docs(DOCS) == []


STEP_PAGE = """---
title: A step
status: draft
---

# A step

## Purpose

## When to use it

## How to use it

## What it saves

## Monsoon Air example

## Next step
"""


def test_step_page_with_sections_in_order_passes(tmp_path):
    folder = tmp_path / "1-discover"
    folder.mkdir()
    (folder / "page.md").write_text(STEP_PAGE, encoding="utf-8")
    assert check_docs(tmp_path) == []


def test_step_page_missing_a_section_fails(tmp_path):
    folder = tmp_path / "3-design"
    folder.mkdir()
    (folder / "page.md").write_text(STEP_PAGE.replace("## Next step\n", ""), encoding="utf-8")
    assert len(check_docs(tmp_path)) == 1


def test_step_page_sections_out_of_order_fail(tmp_path):
    folder = tmp_path / "3-design"
    folder.mkdir()
    swapped = STEP_PAGE.replace("## Purpose", "## TMP").replace("## Next step", "## Purpose")
    (folder / "page.md").write_text(swapped.replace("## TMP", "## Next step"), encoding="utf-8")
    assert len(check_docs(tmp_path)) == 1


def test_pages_outside_step_folders_skip_the_section_rule(tmp_path):
    (tmp_path / "library").mkdir()
    page = tmp_path / "library" / "page.md"
    page.write_text("---\ntitle: X\nstatus: draft\n---\n# X\n", encoding="utf-8")
    assert check_docs(tmp_path) == []


DESIGN_PAGE = """---
title: A design
status: draft
---

# A design

## When to use it

## The picture

## The parts

## How a request flows

## Choices to make

## Risks

## Sources
"""


def design_folder(tmp_path: Path) -> Path:
    folder = tmp_path / "library" / "reference-architectures"
    folder.mkdir(parents=True)
    return folder


def test_design_page_with_sections_in_order_passes(tmp_path):
    (design_folder(tmp_path) / "design.md").write_text(DESIGN_PAGE, encoding="utf-8")
    assert check_docs(tmp_path) == []


def test_design_page_flow_heading_can_name_what_flows(tmp_path):
    page = DESIGN_PAGE.replace("How a request flows", "How data flows")
    (design_folder(tmp_path) / "design.md").write_text(page, encoding="utf-8")
    assert check_docs(tmp_path) == []


def test_design_page_missing_a_section_fails(tmp_path):
    page = DESIGN_PAGE.replace("## Risks\n", "")
    (design_folder(tmp_path) / "design.md").write_text(page, encoding="utf-8")
    assert len(check_docs(tmp_path)) == 1


def test_design_index_skips_the_section_rule(tmp_path):
    index = design_folder(tmp_path) / "index.md"
    index.write_text("---\ntitle: X\nstatus: draft\n---\n# X\n", encoding="utf-8")
    assert check_docs(tmp_path) == []

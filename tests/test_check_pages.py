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

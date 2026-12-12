import importlib.util
import urllib.parse
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location(
    "fetch_arxiv", ROOT / "skills" / "sa-papers" / "fetch_arxiv.py"
)
fetch_arxiv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fetch_arxiv)

FEED = (ROOT / "tests" / "fixtures" / "arxiv-feed.xml").read_text(encoding="utf-8")


def test_build_query_needs_every_word_in_title_or_abstract():
    assert fetch_arxiv.build_query("airline agent") == (
        "(ti:airline OR abs:airline) AND (ti:agent OR abs:agent)"
    )


def test_build_query_adds_a_category():
    assert fetch_arxiv.build_query("rag", "cs.CL").endswith("AND cat:cs.CL")


def test_build_query_rejects_an_empty_topic():
    with pytest.raises(ValueError):
        fetch_arxiv.build_query('  "" ')


def test_build_url_sorts_newest_first():
    url = fetch_arxiv.build_url("ti:rag", "submittedDate", 5)
    params = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
    assert url.startswith("https://export.arxiv.org/api/query?")
    assert params["sortBy"] == ["submittedDate"]
    assert params["sortOrder"] == ["descending"]
    assert params["max_results"] == ["5"]


def test_parse_feed_reads_each_paper():
    papers = fetch_arxiv.parse_feed(FEED)
    assert len(papers) == 2
    first = papers[0]
    assert first["id"] == "2406.12045v1"
    assert first["title"] == (
        "tau-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains"
    )
    assert first["authors"] == ["Shunyu Yao", "Noah Shinn"]
    assert first["published"] == "2024-06-17"
    assert first["summary"].startswith("A benchmark where a simulated user")
    assert first["abs_url"] == "http://arxiv.org/abs/2406.12045v1"
    assert first["pdf_url"] == "http://arxiv.org/pdf/2406.12045v1"


def test_merge_keeps_one_copy_of_each_paper():
    papers = fetch_arxiv.parse_feed(FEED)
    merged = fetch_arxiv.merge(papers, papers[:1])
    assert [p["id"] for p in merged] == ["2406.12045v1", "2506.07982v1"]


def test_main_says_plainly_when_arxiv_cant_be_reached(monkeypatch, capsys):
    def offline(url):
        raise fetch_arxiv.urllib.error.URLError("no network")

    monkeypatch.setattr(fetch_arxiv, "fetch", offline)
    assert fetch_arxiv.main(["rebooking agent"]) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "Couldn't reach arXiv" in captured.err

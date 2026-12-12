"""Fetch recent and relevant papers from arXiv for the /sa-papers skill.

Run: python skills/sa-papers/fetch_arxiv.py "rebooking agent airline" --max 15
Prints JSON: one object per paper with id, title, authors, published, summary, abs_url, pdf_url.

It makes two requests (newest first, then most relevant), three seconds apart, as the
arXiv API user manual asks, and merges the results. It uses only the Python standard library
and needs no key.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

API = "https://export.arxiv.org/api/query"
ATOM = "{http://www.w3.org/2005/Atom}"
DELAY_SECONDS = 3


def build_query(topic: str, category: str | None = None) -> str:
    """Turn a topic into an arXiv search_query: every word must appear in title or abstract."""
    words = [w for w in topic.replace('"', " ").split() if w]
    if not words:
        raise ValueError("topic is empty")
    terms = [f"(ti:{w} OR abs:{w})" for w in words]
    if category:
        terms.append(f"cat:{category}")
    return " AND ".join(terms)


def build_url(query: str, sort_by: str, max_results: int) -> str:
    params = {
        "search_query": query,
        "sortBy": sort_by,
        "sortOrder": "descending",
        "start": 0,
        "max_results": max_results,
    }
    return f"{API}?{urllib.parse.urlencode(params)}"


def _text(entry: ET.Element, tag: str) -> str:
    node = entry.find(f"{ATOM}{tag}")
    return " ".join((node.text or "").split()) if node is not None else ""


def parse_feed(xml_text: str) -> list[dict[str, object]]:
    """Read an arXiv Atom feed into a list of papers."""
    root = ET.fromstring(xml_text)
    papers = []
    for entry in root.findall(f"{ATOM}entry"):
        abs_url = pdf_url = ""
        for link in entry.findall(f"{ATOM}link"):
            if link.get("rel") == "alternate":
                abs_url = link.get("href", "")
            elif link.get("title") == "pdf":
                pdf_url = link.get("href", "")
        paper_id = _text(entry, "id").rsplit("/abs/", 1)[-1]
        papers.append(
            {
                "id": paper_id,
                "title": _text(entry, "title"),
                "authors": [_text(a, "name") for a in entry.findall(f"{ATOM}author")],
                "published": _text(entry, "published")[:10],
                "summary": _text(entry, "summary"),
                "abs_url": abs_url,
                "pdf_url": pdf_url,
            }
        )
    return papers


def merge(*lists: list[dict[str, object]]) -> list[dict[str, object]]:
    """Join result lists, keeping the first copy of each paper."""
    seen: set[object] = set()
    out = []
    for papers in lists:
        for paper in papers:
            if paper["id"] not in seen:
                seen.add(paper["id"])
                out.append(paper)
    return out


def fetch(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": "solution-architect-studio"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("topic", help="words to search for, such as 'rebooking agent airline'")
    parser.add_argument("--max", type=int, default=15, help="papers per request (default 15)")
    parser.add_argument("--category", help="arXiv category, such as cs.AI or cs.CL")
    args = parser.parse_args(argv)

    query = build_query(args.topic, args.category)
    try:
        newest = parse_feed(fetch(build_url(query, "submittedDate", args.max)))
        time.sleep(DELAY_SECONDS)
        relevant = parse_feed(fetch(build_url(query, "relevance", args.max)))
    except (urllib.error.URLError, OSError) as error:
        reason = getattr(error, "reason", error)
        print(f"Couldn't reach arXiv ({reason}). Check your internet connection.", file=sys.stderr)
        return 2
    json.dump(merge(newest, relevant), sys.stdout, indent=2, ensure_ascii=False)
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())

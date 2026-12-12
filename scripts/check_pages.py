"""Check that every page in docs/ starts with front matter that has a title and a status.

Run: uv run python scripts/check_pages.py
Exits with 1 and lists the problems if any page breaks the rule.
"""

from __future__ import annotations

import sys
from pathlib import Path

STATUSES = {"draft", "tried", "stable"}
REQUIRED = ("title", "status")


def read_front_matter(text: str) -> dict[str, str] | None:
    """Return the front matter as a dict, or None when the page has none."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    fields: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return fields
        if ":" in line:
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip().strip("\"'")
    return None


def check_page(path: Path) -> list[str]:
    """Return a list of problems for one page; empty when it's fine."""
    fields = read_front_matter(path.read_text(encoding="utf-8"))
    if fields is None:
        return [f"{path}: no front matter (start the page with --- and end it with ---)"]
    problems = [f"{path}: front matter has no '{key}'" for key in REQUIRED if not fields.get(key)]
    status = fields.get("status")
    if status and status not in STATUSES:
        problems.append(f"{path}: status '{status}' is not one of {', '.join(sorted(STATUSES))}")
    return problems


def check_docs(docs: Path) -> list[str]:
    problems: list[str] = []
    for path in sorted(docs.rglob("*.md")):
        problems.extend(check_page(path))
    return problems


def main() -> int:
    docs = Path(__file__).resolve().parent.parent / "docs"
    problems = check_docs(docs)
    for problem in problems:
        print(problem)
    if problems:
        return 1
    print(f"All pages in {docs.name}/ have a title and a status.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

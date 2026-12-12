"""Check the pages in docs/.

- Every page starts with front matter that has a title and a status.
- Every step page (docs/1-discover/ to docs/6-write-up/) has the step sections, in order.
- Every reference architecture page has the design sections, in order.

Run: uv run python scripts/check_pages.py
Exits with 1 and lists the problems if any page breaks the rule.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

STATUSES = {"draft", "tried", "stable"}
REQUIRED = ("title", "status")
STEP_SECTIONS = (
    "Purpose",
    "When to use it",
    "How to use it",
    "What it saves",
    "Monsoon Air example",
    "Next step",
)
STEP_FOLDER = re.compile(r"^[1-6]-")
DESIGN_SECTIONS = (
    "When to use it",
    "The picture",
    "The parts",
    "How ... flows",
    "Choices to make",
    "Risks",
    "Sources",
)
DESIGN_FOLDER = Path("library", "reference-architectures")
FLOW_HEADING = re.compile(r"^How .+ flows?$")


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


def section_headings(text: str) -> list[str]:
    """Return the ## headings of a page, skipping fenced code."""
    found: list[str] = []
    in_fence = False
    for line in text.splitlines():
        if line.startswith("```"):
            in_fence = not in_fence
        elif not in_fence and line.startswith("## "):
            found.append(line[3:].strip())
    return found


def check_step_page(path: Path) -> list[str]:
    """Return problems when a step page doesn't have the step sections in order."""
    found = [h for h in section_headings(path.read_text(encoding="utf-8")) if h in STEP_SECTIONS]
    if found != list(STEP_SECTIONS):
        return [f"{path}: step sections should be {', '.join(STEP_SECTIONS)} in that order"]
    return []


def check_design_page(path: Path) -> list[str]:
    """Return problems when a reference architecture page doesn't have the design sections."""
    found = []
    for heading in section_headings(path.read_text(encoding="utf-8")):
        if FLOW_HEADING.match(heading):
            found.append("How ... flows")
        elif heading in DESIGN_SECTIONS:
            found.append(heading)
    if found != list(DESIGN_SECTIONS):
        return [f"{path}: design sections should be {', '.join(DESIGN_SECTIONS)} in that order"]
    return []


def is_design_page(path: Path, docs: Path) -> bool:
    rel = path.relative_to(docs)
    return rel.parent == DESIGN_FOLDER and rel.name != "index.md"


def is_step_page(path: Path, docs: Path) -> bool:
    parts = path.relative_to(docs).parts
    return len(parts) > 1 and bool(STEP_FOLDER.match(parts[0]))


def check_docs(docs: Path) -> list[str]:
    problems: list[str] = []
    for path in sorted(docs.rglob("*.md")):
        problems.extend(check_page(path))
        if is_step_page(path, docs):
            problems.extend(check_step_page(path))
        if is_design_page(path, docs):
            problems.extend(check_design_page(path))
    return problems


def main() -> int:
    docs = Path(__file__).resolve().parent.parent / "docs"
    problems = check_docs(docs)
    for problem in problems:
        print(problem)
    if problems:
        return 1
    print(f"All pages in {docs.name}/ have a title and a status.")
    print("Step pages have their sections in order.")
    print("Reference architecture pages have their sections in order.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

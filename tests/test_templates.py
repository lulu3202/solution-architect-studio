"""Each browser form, its template file and the Monsoon Air example share the same headings.

This is the "one file shape" rule in CLAUDE.md: the site, the skills and the agent all read
and write the same file, so the headings must never drift apart.
"""

from __future__ import annotations

import re
from html.parser import HTMLParser
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
CORE = (DOCS / "assets" / "studio-core.js").read_text(encoding="utf-8")

STEP_FILES = dict(re.findall(r'id: "([a-z]+)".*?file: "([^"]+)"', CORE))
STEP_PATTERN = r'id: "([a-z]+)", n: (\d), stage: "[^"]+", name: "([^"]+)"'
STEP_TITLES = {step_id: f"{n} · {name}" for step_id, n, name in re.findall(STEP_PATTERN, CORE)}


class FormReader(HTMLParser):
    """Collects data-heading values for each <form class="sa-form" data-step="...">."""

    def __init__(self) -> None:
        super().__init__()
        self.forms: dict[str, list[str]] = {}
        self._step: str | None = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "form" and "sa-form" in (a.get("class") or "").split():
            self._step = a.get("data-step")
            self.forms[self._step] = []
        elif self._step and "data-heading" in a:
            self.forms[self._step].append(a["data-heading"])

    def handle_endtag(self, tag):
        if tag == "form":
            self._step = None


def forms_in_docs() -> dict[str, list[str]]:
    reader = FormReader()
    for page in sorted(DOCS.rglob("*.md")):
        reader.feed(page.read_text(encoding="utf-8"))
    return reader.forms


FORMS = forms_in_docs()


def headings(path: Path) -> tuple[str, list[str]]:
    text = path.read_text(encoding="utf-8")
    title = re.search(r"^# (.+)$", text, re.M)
    return (title.group(1).strip() if title else ""), re.findall(r"^## (.+?)\s*$", text, re.M)


def test_there_are_forms():
    assert {"discovery", "architecture", "decisions"} <= set(FORMS)


@pytest.mark.parametrize("step", sorted(FORMS))
def test_form_step_is_known(step):
    assert step in STEP_FILES, f"data-step '{step}' is not in the steps list in studio-core.js"


@pytest.mark.parametrize("step", sorted(FORMS))
def test_template_matches_form(step):
    path = ROOT / "templates" / STEP_FILES[step]
    assert path.exists(), f"missing templates/{STEP_FILES[step]}"
    title, found = headings(path)
    assert title == STEP_TITLES[step]
    assert found == FORMS[step]


@pytest.mark.parametrize("step", sorted(FORMS))
def test_monsoon_air_example_matches_form(step):
    path = ROOT / "examples" / "monsoon-air" / STEP_FILES[step]
    assert path.exists(), f"missing examples/monsoon-air/{STEP_FILES[step]}"
    title, found = headings(path)
    assert title == STEP_TITLES[step]
    assert found == FORMS[step]


@pytest.mark.parametrize("step", sorted(FORMS))
def test_headings_are_unique(step):
    assert len(FORMS[step]) == len(set(FORMS[step]))


TEMPLATES = sorted((ROOT / "templates").glob("*.md"))
FILE_STEPS = {file: step for step, file in STEP_FILES.items()}


@pytest.mark.parametrize("path", TEMPLATES, ids=lambda p: p.name)
def test_template_is_a_step_file(path):
    assert path.name in FILE_STEPS, f"templates/{path.name} isn't a step file in studio-core.js"
    title, _ = headings(path)
    assert title == STEP_TITLES[FILE_STEPS[path.name]]


@pytest.mark.parametrize("path", TEMPLATES, ids=lambda p: p.name)
def test_example_matches_template(path):
    example = ROOT / "examples" / "monsoon-air" / path.name
    assert example.exists(), f"missing examples/monsoon-air/{path.name}"
    assert headings(example) == headings(path)

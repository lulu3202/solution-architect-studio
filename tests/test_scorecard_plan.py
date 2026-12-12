"""The design plan (5-scorecard.md) and /sa-review use the scorecard's 25 decisions.

The names must match the 5-pillar trustworthy agent scorecard's own short names, in order,
so a design plan and a later /agent-scorecard code review line up row by row.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "sa-review" / "SKILL.md"
TEMPLATE = ROOT / "templates" / "5-scorecard.md"
EXAMPLE = ROOT / "examples" / "monsoon-air" / "5-scorecard.md"

IDS = [f"{p}{n}" for p in "DCRPO" for n in range(1, 6)]
VERDICTS = ("Planned", "Not planned", "N/A")


def skill_names() -> list[tuple[str, str]]:
    return re.findall(r"^\| ([DCRPO][1-5]) \| (.+?) \|$", SKILL.read_text(encoding="utf-8"), re.M)


def decision_lines(path: Path) -> list[tuple[str, str, str]]:
    pattern = r"^- ([DCRPO][1-5]) (.+?):(?: (.*))?$"
    return re.findall(pattern, path.read_text(encoding="utf-8"), re.M)


def test_skill_lists_all_25_in_order():
    assert [i for i, _ in skill_names()] == IDS


@pytest.mark.parametrize("path", [TEMPLATE, EXAMPLE], ids=lambda p: p.parent.name)
def test_names_match_the_skill(path):
    names = dict(skill_names())
    lines = decision_lines(path)
    assert [i for i, _, _ in lines] == IDS
    for i, name, _ in lines:
        assert name == names[i], f"{path.name}: {i} is '{name}', skill says '{names[i]}'"


def test_example_verdicts_and_first_gap():
    text = EXAMPLE.read_text(encoding="utf-8")
    verdicts = {}
    for i, _, rest in decision_lines(EXAMPLE):
        verdict = next((v for v in VERDICTS if rest.startswith(v + ".")), None)
        assert verdict, f"{i} has no verdict: {rest!r}"
        verdicts[i] = verdict
    first_gap = next(i for i in IDS if verdicts[i] == "Not planned")
    gap = re.search(r"^## First gap\n\n(.+)$", text, re.M).group(1)
    assert gap.startswith(first_gap + " ")


def test_design_plan_gives_no_score():
    text = EXAMPLE.read_text(encoding="utf-8")
    assert re.search(r"^Design plan$", text, re.M)
    assert not re.search(r"\b\d+/25\b", text)

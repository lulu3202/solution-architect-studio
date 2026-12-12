"""rank_models.py runs the AI Cost Advisor's own maths, with no API key.

The tests use a small stand-in for the Cost Advisor's costs.py, so they don't need the
Cost Advisor repo. They check what the wrapper does: find the files, pass the workload,
print JSON, and say plainly when something is wrong.
"""

from __future__ import annotations

import importlib.util
import json
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "skills" / "sa-cost" / "rank_models.py"
TEMPLATE = ROOT / "templates" / "4-cost.md"
SKILL = ROOT / "skills" / "sa-cost" / "SKILL.md"

FAKE_COSTS = """
import json
from dataclasses import dataclass
from decimal import Decimal


class CostError(ValueError):
    pass


def load_models(path, latency_file=None):
    return json.loads(path.read_text())["models"]


@dataclass(frozen=True)
class Workload:
    calls_per_day: Decimal
    input_tokens: Decimal
    answer_tokens: Decimal
    thinking_tokens: Decimal
    cache_hit_percent: Decimal
    mode: str

    def __post_init__(self):
        if self.calls_per_day == 0:
            raise CostError("calls_per_day must be above 0")


def compare(models, workload, capability, max_latency_seconds=None, include_unbenchmarked=()):
    return {
        "capability": capability,
        "calls_per_day": workload.calls_per_day,
        "included": list(include_unbenchmarked),
        "ranked": [{"model": m["id"]} for m in models],
    }
"""


def load_script():
    spec = importlib.util.spec_from_file_location("rank_models", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def make_advisor(folder: Path, pricing_name: str = "pricing.json") -> Path:
    (folder / "advisor").mkdir(parents=True)
    (folder / "advisor" / "costs.py").write_text(textwrap.dedent(FAKE_COSTS))
    (folder / "config.toml").write_text(f'[app]\npricing_file = "{pricing_name}"\n')
    (folder / pricing_name).write_text(json.dumps({"models": [{"id": "alpha"}, {"id": "beta"}]}))
    return folder


WORKLOAD = ["--calls-per-day", "8,000", "--input-tokens", "6000", "--answer-tokens", "400"]


def test_ranks_with_the_price_list_named_in_config(tmp_path, capsys):
    advisor = make_advisor(tmp_path / "ai-cost-advisor", pricing_name="prices.json")
    code = load_script().main(["--advisor", str(advisor), *WORKLOAD, "--max-latency-seconds", "10"])
    assert code == 0
    result = json.loads(capsys.readouterr().out)
    assert [row["model"] for row in result["ranked"]] == ["alpha", "beta"]
    assert result["calls_per_day"] == "8000"
    assert result["capability"] == "standard"
    assert result["included"] == []


def test_include_unbenchmarked_passes_every_model(tmp_path, capsys):
    advisor = make_advisor(tmp_path / "ai-cost-advisor")
    args = ["--advisor", str(advisor), *WORKLOAD, "--mode", "batch", "--include-unbenchmarked"]
    assert load_script().main(args) == 0
    assert json.loads(capsys.readouterr().out)["included"] == ["alpha", "beta"]


def test_says_plainly_when_the_cost_advisor_is_missing(tmp_path, capsys):
    code = load_script().main(["--advisor", str(tmp_path / "nowhere"), *WORKLOAD])
    assert code == 2
    assert "Couldn't find the AI Cost Advisor" in capsys.readouterr().err


def test_says_plainly_when_the_workload_cant_be_priced(tmp_path, capsys):
    advisor = make_advisor(tmp_path / "ai-cost-advisor")
    args = [
        "--advisor",
        str(advisor),
        "--calls-per-day",
        "0",
        "--input-tokens",
        "1",
        "--answer-tokens",
        "1",
    ]
    assert load_script().main(args) == 1
    assert "couldn't price this: calls_per_day must be above 0" in capsys.readouterr().err


def test_skill_writes_every_cost_heading():
    headings = [
        line[3:]
        for line in TEMPLATE.read_text(encoding="utf-8").splitlines()
        if line.startswith("## ")
    ]
    skill = SKILL.read_text(encoding="utf-8")
    for heading in headings:
        assert f"**{heading}" in skill or f"**{heading}**" in skill, heading

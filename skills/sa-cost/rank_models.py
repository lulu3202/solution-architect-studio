"""Rank models for one workload with the AI Cost Advisor's own price list and cost maths.

Needs no API key. It loads only the Cost Advisor's costs.py and pricing.json from your copy
of the Cost Advisor, so the numbers match what the Cost Advisor app would show.

Run:
    python rank_models.py --advisor ~/code/ai-cost-advisor \
        --calls-per-day 8000 --input-tokens 6000 --answer-tokens 400 \
        --thinking-tokens 1000 --cache-hit-percent 50 --max-latency-seconds 10
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import tomllib
from decimal import Decimal, InvalidOperation
from pathlib import Path


def number(text: str) -> Decimal:
    try:
        return Decimal(text.replace(",", ""))
    except InvalidOperation as error:
        raise argparse.ArgumentTypeError(f"{text!r} is not a number") from error


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Rank models with the AI Cost Advisor's price list."
    )
    parser.add_argument("--advisor", required=True, type=Path, help="Your AI Cost Advisor folder")
    parser.add_argument("--calls-per-day", required=True, type=number)
    parser.add_argument("--input-tokens", required=True, type=number, help="Per call")
    parser.add_argument("--answer-tokens", required=True, type=number, help="Per call")
    parser.add_argument("--thinking-tokens", default=Decimal(0), type=number, help="Per call")
    parser.add_argument("--cache-hit-percent", default=Decimal(0), type=number)
    parser.add_argument("--mode", default="realtime", choices=["realtime", "batch"])
    parser.add_argument(
        "--capability", default="standard", choices=["basic", "standard", "advanced"]
    )
    parser.add_argument("--max-latency-seconds", type=number, help="Needed for realtime")
    parser.add_argument(
        "--include-unbenchmarked",
        action="store_true",
        help="Rank models that have no speed figures too",
    )
    return parser.parse_args(argv)


def load_costs(advisor: Path):
    """Load the Cost Advisor's costs.py on its own. It uses only Python's standard library."""
    path = advisor / "advisor" / "costs.py"
    spec = importlib.util.spec_from_file_location("cost_advisor_costs", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def data_files(advisor: Path) -> tuple[Path, Path | None]:
    """The price list and the optional speed figures, as named in the Cost Advisor's config.toml."""
    app = {}
    config = advisor / "config.toml"
    if config.exists():
        app = tomllib.loads(config.read_text(encoding="utf-8")).get("app", {})
    pricing = advisor / app.get("pricing_file", "pricing.json")
    latency = advisor / app["latency_file"] if "latency_file" in app else None
    return pricing, latency


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    advisor = args.advisor.expanduser()
    if not (advisor / "advisor" / "costs.py").exists():
        print(
            f"Couldn't find the AI Cost Advisor in {advisor}. "
            "Clone https://github.com/lulu3202/ai-cost-advisor and pass its folder with --advisor.",
            file=sys.stderr,
        )
        return 2

    costs = load_costs(advisor)
    pricing, latency = data_files(advisor)
    try:
        models = costs.load_models(pricing, latency)
        workload = costs.Workload(
            calls_per_day=args.calls_per_day,
            input_tokens=args.input_tokens,
            answer_tokens=args.answer_tokens,
            thinking_tokens=args.thinking_tokens,
            cache_hit_percent=args.cache_hit_percent,
            mode=args.mode,
        )
        include = tuple(m["id"] for m in models) if args.include_unbenchmarked else ()
        result = costs.compare(models, workload, args.capability, args.max_latency_seconds, include)
    except costs.CostError as error:
        print(f"The Cost Advisor couldn't price this: {error}", file=sys.stderr)
        return 1

    print(json.dumps(result, indent=2, ensure_ascii=False, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())

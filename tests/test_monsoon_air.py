"""Monsoon Air, the seeded example, has a file for every step."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORE = (ROOT / "docs" / "assets" / "studio-core.js").read_text(encoding="utf-8")
STEP_FILES = re.findall(r'id: "[a-z]+".*?file: "([^"]+)"', CORE)
EXAMPLE = ROOT / "examples" / "monsoon-air"


def test_steps_are_read_from_studio_core():
    assert len(STEP_FILES) == 10


def test_monsoon_air_has_every_step():
    missing = [name for name in STEP_FILES if not (EXAMPLE / name).exists()]
    assert missing == [], f"examples/monsoon-air is missing {missing}"


def test_monsoon_air_files_say_they_are_made_up():
    for path in sorted(EXAMPLE.glob("*.md")):
        assert "Monsoon Air is not a real airline" in path.read_text(encoding="utf-8"), path.name

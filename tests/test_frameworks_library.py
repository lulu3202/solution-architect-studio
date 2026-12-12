"""Every entry in the Frameworks library has the same parts, so skills and the agent can read it."""

import re
from pathlib import Path

LIBRARY = Path(__file__).resolve().parent.parent / "docs" / "library" / "frameworks.md"
FIELDS = ("From", "Kind", "Covers", "Use it for", "Link")
KINDS = {"Playbook", "Cloud framework", "Risk and governance", "Security", "Scorecard"}


def entries() -> dict[str, dict[str, str]]:
    text = LIBRARY.read_text(encoding="utf-8")
    body = text.split("## The library", 1)[1].split("\n## ", 1)[0]
    found = {}
    for block in body.split("\n### ")[1:]:
        name, _, rest = block.partition("\n")
        found[name.strip()] = dict(re.findall(r"^- \*\*(.+?):\*\* (.+)$", rest, re.M))
    return found


def test_library_has_entries():
    assert len(entries()) >= 5


def test_every_entry_has_every_field():
    for name, fields in entries().items():
        missing = [f for f in FIELDS if not fields.get(f)]
        assert not missing, f"{name} is missing {', '.join(missing)}"


def test_every_link_is_https():
    for name, fields in entries().items():
        assert fields["Link"].startswith("https://"), f"{name} link isn't https"


def test_every_kind_is_known():
    for name, fields in entries().items():
        assert fields["Kind"] in KINDS, f"{name} has kind '{fields['Kind']}'"


def test_names_are_unique():
    text = LIBRARY.read_text(encoding="utf-8")
    names = re.findall(r"^### (.+)$", text, re.M)
    assert len(names) == len(set(names))

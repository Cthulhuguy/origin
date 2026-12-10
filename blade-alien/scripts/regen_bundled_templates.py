#!/usr/bin/env python3
"""Bake templates/ into generators/bundled_templates.py for Grok Build."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "templates"
DEST = ROOT / "generators" / "bundled_templates.py"


def main() -> None:
    mapping: dict[str, str] = {}
    for path in sorted(SRC.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(SRC).as_posix()
        mapping[rel] = path.read_text(encoding="utf-8")
    lines = [
        "# Auto-generated host bundle. Do not edit by hand.",
        "# Regenerated from templates/ so Grok Build functions have Jinja sources.",
        "TEMPLATES = {",
    ]
    for name, src in mapping.items():
        lines.append(f"{name!r}: {src!r},")
    lines.append("}")
    lines.append("")
    DEST.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {DEST} ({len(mapping)} templates)")


if __name__ == "__main__":
    main()

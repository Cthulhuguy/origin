"""Shared helpers for packaged pregen character portraits under static/portraits/."""

from __future__ import annotations

from pathlib import Path

_STATIC = Path(__file__).resolve().parent.parent / "static"


def portrait_relpath(game_slug: str, pc_id: str) -> str | None:
    """Return static-relative path (e.g. portraits/mothership/8_ron.jpg) if present."""
    if not game_slug or not pc_id:
        return None
    rel = f"portraits/{game_slug}/{pc_id}.jpg"
    if (_STATIC / rel).is_file():
        return rel
    for ext in (".jpeg", ".png", ".webp"):
        alt = f"portraits/{game_slug}/{pc_id}{ext}"
        if (_STATIC / alt).is_file():
            return alt
    return None


def static_filename_for_portrait(portrait: str | None) -> str | None:
    """Map DB portrait value to a portrait key.

    User uploads are stored as bare filenames under DATA_DIR/uploads/ and served
    via /user-files/<filename> (keyed with an ``uploads/`` prefix here).
    Packaged pregen art uses paths under static/portraits/.
    """
    if not portrait:
        return None
    p = str(portrait).strip().lstrip("/")
    if not p:
        return None
    # Tolerate accidental absolute/static-prefixed values from older rows or prompts.
    if p.startswith("static/"):
        p = p[len("static/") :]
    if p.startswith("portraits/") or p.startswith("uploads/"):
        return p
    return f"uploads/{p}"

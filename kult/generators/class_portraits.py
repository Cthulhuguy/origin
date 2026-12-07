"""Class / archetype / adaptation portrait paths for Characters-page previews."""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PORTRAITS = ROOT / "static" / "portraits"


def _slug(name: str) -> str:
    s = (
        str(name)
        .lower()
        .replace("’", "'")
        .replace("ō", "o")
        .replace("ö", "o")
        .replace("—", "-")
    )
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")


def _exists(rel: str) -> bool:
    return (ROOT / "static" / rel).is_file() and (ROOT / "static" / rel).stat().st_size > 2000


def _scan_dir(game_dir: str, labels: list[str]) -> dict[str, str]:
    """Match labels to portraits/<game_dir>/<slug>.jpg if present."""
    out: dict[str, str] = {}
    base = PORTRAITS / game_dir
    if not base.is_dir():
        return out
    for label in labels:
        slug = _slug(label)
        for ext in (".jpg", ".jpeg", ".png", ".webp"):
            rel = f"portraits/{game_dir}/{slug}{ext}"
            if _exists(rel):
                out[label] = rel
                break
    return out


def corp_borg_map() -> dict[str, str]:
    from generators.corp_borg import CLASSES

    out: dict[str, str] = {}
    for name, meta in CLASSES.items():
        p = meta.get("portrait") or ""
        if p and _exists(p):
            out[name] = p
    return out


def vaesen_map() -> dict[str, str]:
    from generators.vaesen import ARCHETYPES

    return _scan_dir("vaesen", list(ARCHETYPES.keys()))


def walking_dead_map() -> dict[str, str]:
    from generators.walking_dead import ARCHETYPES

    return _scan_dir("walking_dead", list(ARCHETYPES.keys()))


def weirdhope_map() -> dict[str, str]:
    from generators.islands_of_weirdhope import ADAPTATIONS

    labels = [v["name"] for _, v in sorted(ADAPTATIONS.items(), key=lambda kv: int(kv[0]))]
    return _scan_dir("weirdhope", labels)


def cy_borg_map() -> dict[str, str]:
    from generators.cy_borg import CLASSES

    return _scan_dir("cy_borg", list(CLASSES.keys()))


def mothership_map() -> dict[str, str]:
    from generators.mothership_chargen import CLASS_NAMES

    # classes live under portraits/mothership/classes/
    out: dict[str, str] = {}
    for label in CLASS_NAMES:
        slug = _slug(label)
        for ext in (".jpg", ".jpeg", ".png"):
            rel = f"portraits/mothership/classes/{slug}{ext}"
            if _exists(rel):
                out[label] = rel
                break
    return out


def yokai_map() -> dict[str, str]:
    from generators.yokai import SPECIES

    return _scan_dir("yokai", list(SPECIES.keys()))


def mork_borg_map() -> dict[str, str]:
    from generators.mork_borg import CLASSES

    return _scan_dir("mork_borg", list(CLASSES.keys()))


def mork_dod_map() -> dict[str, str]:
    from generators.mork_dod import CLASSES

    return _scan_dir("mork_dod", list(CLASSES.keys()))


def dragonbane_map() -> dict[str, str]:
    """Profession sheet art under portraits/dragonbane/<slug>.jpg."""
    from generators.dragonbane import PROFESSIONS

    return _scan_dir("dragonbane", list(PROFESSIONS.keys()))


def dragonbane_school_map() -> dict[str, str]:
    """Magic Class / school opener art under portraits/dragonbane/schools/."""
    from generators.dragonbane import MAGIC_CLASS_ORDER

    out: dict[str, str] = {}
    for label in MAGIC_CLASS_ORDER:
        slug = _slug(label)
        for ext in (".jpg", ".jpeg", ".png", ".webp"):
            rel = f"portraits/dragonbane/schools/{slug}{ext}"
            if _exists(rel):
                out[label] = rel
                break
    return out


def eco_mofos_map() -> dict[str, str]:
    from generators.eco_mofos import ADAPTATIONS

    labels = [v["name"] for v in ADAPTATIONS.values()]
    return _scan_dir("eco_mofos", labels)


def all_maps() -> dict[str, dict[str, str]]:
    builders = {
        "vaesen": vaesen_map,
        "walking_dead": walking_dead_map,
        "weirdhope": weirdhope_map,
        "mothership": mothership_map,
        "yokai": yokai_map,
        "dragonbane": dragonbane_map,
        "eco_mofos": eco_mofos_map,
    }
    out: dict[str, dict[str, str]] = {}
    for key, fn in builders.items():
        try:
            m = fn()
        except Exception:
            m = {}
        if m:
            out[key] = m
    return out


def attach_portraits(rows: list[dict[str, Any]], portraits: dict[str, str], *, name_key: str = "name") -> list[dict[str, Any]]:
    """Copy rows and stamp portrait when the name matches."""
    out = []
    for row in rows:
        item = dict(row)
        name = str(item.get(name_key) or item.get("label") or "")
        if name in portraits:
            item["portrait"] = portraits[name]
        out.append(item)
    return out

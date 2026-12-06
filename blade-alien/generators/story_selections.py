"""Stamp every non-empty Stories form selection into the GM briefing.

Generators already expand many dropdowns into full dossiers, but some games
omit locked form choices (custom notes, geography, lore, niche catalogs).
``finalize_story`` calls ``apply_story_selections_to_story`` so the Gemini /
Copy paths always carry an explicit STORY SELECTIONS block from the posted form.
"""

from __future__ import annotations

from typing import Any, Callable, Mapping, MutableMapping, Optional

SELECTIONS_MARK = "=== STORY SELECTIONS (LOCKED FORM CHOICES) ==="
SELECTIONS_END = "=== END STORY SELECTIONS ==="

# Control / plumbing fields — never dump into the GM briefing.
_SKIP_NAMES = {
    "as_json",
    "csrf_token",
    "_csrf",
    "next",
    "portrait",
    "clear_portrait",
    "journal_add",
    "journal_delete",
    "journal_clear",
    "session_images",
    "campaign_kind",
    "npc_game",
    "rival_game",
    "prompt_language",
    "sheet_language",
    "matchup",
    "campaign_alignment",
    "villain_sub_mode",
    "action",
}

_SKIP_VALUES = {"", "__RANDOM__", "__NONE__", "on", "None", "none"}


def _pretty_name(name: str) -> str:
    raw = str(name or "").strip()
    if raw == "character_id":
        return "Player character 1"
    if raw.startswith("character_id_"):
        slot = raw.split("_")[-1]
        if slot.isdigit():
            return f"Player character {slot}"
    if raw.startswith("npc_class_"):
        slot = raw.split("_")[-1]
        if slot.isdigit():
            return f"Party NPC {slot}"
    if raw.startswith("rival_"):
        slot = raw.split("_")[-1]
        if slot.isdigit():
            return f"Rival {slot}"
    if raw.startswith("real_npc_"):
        slot = raw.split("_")[-1]
        if slot.isdigit():
            return f"Real Life NPC {slot}"
    if raw.startswith("pos_npc_"):
        slot = raw.split("_")[-1]
        if slot.isdigit():
            return f"Famous POS NPC {slot}"
    if raw == "campaign_mode":
        return "Secret Wars Campaign Mode"
    if raw == "doom_power_mode":
        return "Doom Power Scaling Mode"
    if raw == "sw_chapter":
        return "Secret Wars Chapter"
    return (
        raw.replace("attr_", "")
        .replace("skill_", "")
        .replace("save_", "")
        .replace("fail_", "")
        .replace("_", " ")
        .strip()
        .title()
    )


def _clean_value(raw: Any) -> str:
    if raw is None:
        return ""
    val = str(raw).strip()
    if not val or val in _SKIP_VALUES:
        return ""
    return val


def _is_raw_token(val: str) -> bool:
    """True when the posted value is a code / id, not a human label."""
    s = str(val or "").strip()
    if not s:
        return True
    if s in _SKIP_VALUES or s == "__RANDOM__":
        return True
    if s.startswith(("char:", "shared:", "pos:")):
        return True
    if s.isdigit():
        return True
    # Compact catalog ids like "siren" are fine as labels; bare n= codes handled via rolls.
    return False


def _resolve_roll_value(rolls: Mapping[str, Any] | None, name: str) -> str:
    """Turn a generator rolls entry into a display string (Random → concrete pick)."""
    if not rolls or not name:
        return ""
    raw = rolls.get(name)
    if isinstance(raw, str):
        text = raw.strip()
        if text.lower() in ("none", "null", "(none)"):
            return ""
        return text
    if isinstance(raw, dict):
        text = raw.get("text")
        if text is None:
            text = raw.get("name") or raw.get("label")
        if text is None:
            n = raw.get("n")
            if n is None or n == "":
                return ""
            text = n
        text = str(text).strip()
        if not text or text.lower() in ("none", "null", "(none)"):
            return ""
        if text in _SKIP_VALUES:
            return ""
        return text
    return ""


def _display_for(
    name: str,
    token: str,
    rolls: Mapping[str, Any] | None,
    *,
    name_lookup: Mapping[str, str] | None = None,
) -> str:
    """Prefer human-readable roll / roster labels over raw form tokens."""
    token = str(token or "").strip()
    if not token or token in _SKIP_VALUES:
        return ""

    roll_text = _resolve_roll_value(rolls, name)
    if roll_text and (_is_raw_token(token) or token == "__RANDOM__" or token.isdigit()):
        return roll_text

    if name_lookup:
        if token in name_lookup:
            return name_lookup[token]
        if token.startswith("char:"):
            cid = token.split(":", 1)[-1].strip()
            if cid in name_lookup:
                return name_lookup[cid]
        if name in name_lookup:
            return name_lookup[name]

    if token == "__RANDOM__" and roll_text:
        return roll_text
    if _is_raw_token(token) and roll_text:
        return roll_text
    return token


def selections_from_form(
    form_get: Callable[[str], Any] | Mapping[str, Any] | None,
    *,
    getlist: Callable[[str], list] | None = None,
    rolls: Mapping[str, Any] | None = None,
    name_lookup: Mapping[str, str] | None = None,
) -> list[tuple[str, str]]:
    """Return ordered (label, value) pairs for locked Stories choices.

    ``__RANDOM__`` fields are replaced with the generator's resolved ``rolls``
    value when present, so the Gemini prompt shows the concrete pick.
    Raw codes (numeric row ids, ``char:<id>``) are upgraded to roll / roster labels.
    """
    if form_get is None:
        return []

    def _get(name: str) -> Any:
        if callable(form_get):
            return form_get(name)
        if hasattr(form_get, "get"):
            return form_get.get(name)
        return None

    # Prefer iterating the real MultiDict when available so every field is seen.
    names: list[str] = []
    if hasattr(form_get, "keys"):
        try:
            names = list(form_get.keys())  # type: ignore[arg-type]
        except Exception:
            names = []

    seen: dict[str, int] = {}
    rows: list[tuple[str, str]] = []

    def _add(name: str, value: str, *, replace_raw: bool = False) -> None:
        key = name.lower()
        value = str(value or "").strip()
        if not value or value in _SKIP_VALUES:
            return
        if key in seen:
            if not replace_raw:
                return
            idx = seen[key]
            old = rows[idx][1]
            # Upgrade opaque codes to human labels; never downgrade.
            if _is_raw_token(old) and not _is_raw_token(value):
                rows[idx] = (_pretty_name(name), value)
            return
        seen[key] = len(rows)
        rows.append((_pretty_name(name), value))

    if names:
        for name in names:
            if (
                not name
                or name in _SKIP_NAMES
                or name.startswith(("journal_", "domain_", "baron_"))
                or name in ("doom_grip_pct", "hero_plot_pct")
            ):
                continue
            raw_values: list[Any] = []
            if getlist is not None:
                try:
                    raw_values = list(getlist(name) or [])
                except Exception:
                    raw_values = []
            elif hasattr(form_get, "getlist"):
                try:
                    raw_values = list(form_get.getlist(name) or [])  # type: ignore[union-attr]
                except Exception:
                    raw_values = []
            if not raw_values:
                one = _get(name)
                if one is not None and str(one).strip() != "":
                    raw_values = [one]

            values: list[str] = []
            for raw in raw_values:
                token = str(raw or "").strip()
                if not token or token in ("__NONE__", "None", "none", "on"):
                    continue
                display = _display_for(name, token, rolls, name_lookup=name_lookup)
                if display:
                    values.append(display)
            values = [v for v in values if v]
            if not values:
                continue
            if name == "character_ids" or name.startswith("character_id"):
                _add(name, "; ".join(values))
            elif len(values) == 1:
                _add(name, values[0])
            else:
                _add(name, "; ".join(values))

    # Ensure every resolved catalog roll appears even if the browser omitted the field.
    # Never invent a selection for a field the form explicitly set to None.
    if rolls:
        for name, raw in rolls.items():
            if not name or name in _SKIP_NAMES or name in ("matchup",):
                continue
            if isinstance(raw, dict):
                text = raw.get("text")
                n = raw.get("n")
                if text is None and (n is None or n == ""):
                    continue
            resolved = _resolve_roll_value(rolls, name)
            if not resolved:
                continue
            # If the form posted __NONE__ for this key, do not resurrect it from rolls.
            posted = _get(name)
            if posted is not None and str(posted).strip() in ("__NONE__", "None", "none"):
                continue
            _add(name, resolved, replace_raw=True)
    return rows


def format_selections_block(rows: list[tuple[str, str]]) -> str:
    if not rows:
        return ""
    lines = [
        SELECTIONS_MARK,
        "CREATE THE STORY FROM THESE STORIES CHOICES: every listing and selection below "
        "is locked table canon. Weave them into one playable adventure — do not ignore them, "
        "do not swap them out, and do not ask the player to invent a different plot. Prefer "
        "these over conflicting improvisation.",
        "Use ONLY the cast, places, and hooks listed here (and any stamped PLAYER CHARACTER / "
        "PARTY NPC / RIVAL blocks). Do not invent extra player characters or companions.",
    ]
    for label, value in rows:
        if "\n" in value:
            lines.append(f"{label}:")
            lines.append(value)
        else:
            lines.append(f"{label}: {value}")
    lines.append(SELECTIONS_END)
    return "\n".join(lines)


def strip_selections_block(text: str) -> str:
    body = str(text or "")
    start = body.find(SELECTIONS_MARK)
    if start == -1:
        return body
    end = body.find(SELECTIONS_END, start)
    if end == -1:
        return body[:start].rstrip()
    after = body[end + len(SELECTIONS_END) :].lstrip("\n")
    before = body[:start].rstrip()
    if before and after:
        return before + "\n\n" + after
    return before or after


def _name_lookup_from_built(built: Mapping[str, Any]) -> dict[str, str]:
    """Map roster ids / slot keys to display names from stamped PC / NPC summaries."""
    out: dict[str, str] = {}
    pcs = built.get("story_pcs")
    if isinstance(pcs, list):
        for i, row in enumerate(pcs, start=1):
            if not isinstance(row, dict):
                continue
            name = str(row.get("name") or "").strip()
            if not name:
                continue
            out[f"character_id_{i}"] = name
            if i == 1:
                out["character_id"] = name
            rid = row.get("id") or row.get("roster_id")
            if rid is not None:
                out[str(rid)] = name
                out[f"char:{rid}"] = name
    for key in ("story_npcs", "story_rivals"):
        rows = built.get(key)
        if not isinstance(rows, list):
            continue
        for row in rows:
            if not isinstance(row, dict):
                continue
            name = str(row.get("name") or "").strip()
            if not name:
                continue
            rid = row.get("roster_id") or row.get("id")
            if rid is not None:
                out[str(rid)] = name
                out[f"char:{rid}"] = name
            cls = row.get("class") or row.get("career")
            if cls:
                out[str(cls)] = name if not cls else f"{name} ({cls})"
    return out


def apply_story_selections_to_story(
    built: MutableMapping[str, Any],
    form_get: Callable[[str], Any] | Mapping[str, Any] | None = None,
    *,
    getlist: Callable[[str], list] | None = None,
) -> MutableMapping[str, Any]:
    """Inject / replace the STORY SELECTIONS block on text / gm_prompt / prompt."""
    if not isinstance(built, dict):
        return built
    rolls = built.get("rolls") if isinstance(built.get("rolls"), dict) else None
    name_lookup = _name_lookup_from_built(built)
    rows = selections_from_form(
        form_get, getlist=getlist, rolls=rolls, name_lookup=name_lookup
    )
    block = format_selections_block(rows)
    if not block:
        return built

    from generators.gm_voice import TABLE_VOICE_MARK  # local import avoids cycles

    for key in ("text", "gm_prompt", "prompt"):
        raw = built.get(key)
        if not isinstance(raw, str) or not raw.strip():
            continue
        base = strip_selections_block(raw)
        mark_at = base.find(TABLE_VOICE_MARK)
        if mark_at != -1:
            head = base[:mark_at].rstrip()
            tail = base[mark_at:]
            built[key] = (head + "\n\n" + block + "\n\n" + tail).strip() + "\n"
        else:
            built[key] = (base.rstrip() + "\n\n" + block).strip() + "\n"

    # Keep text / gm_prompt aligned when only one was set.
    if isinstance(built.get("gm_prompt"), str) and built["gm_prompt"].strip():
        if not (isinstance(built.get("text"), str) and built["text"].strip()):
            built["text"] = built["gm_prompt"]
    elif isinstance(built.get("text"), str) and built["text"].strip():
        if not (isinstance(built.get("gm_prompt"), str) and built["gm_prompt"].strip()):
            built["gm_prompt"] = built["text"]
    return built

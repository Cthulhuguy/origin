"""Gemini prompt language for every Stories generator.

English (default), Spanish only, or both languages side-by-side.
Stamped by finalize_story so every game gets the same rule without
per-generator edits.
"""

from __future__ import annotations

from typing import Any, Callable, Mapping, MutableMapping

# Prefer the English-only mark for en mode so "English only" prompts never
# show Spanish chrome. Keep the legacy bilingual mark for strip compatibility.
LANGUAGE_MARK = "=== PROMPT LANGUAGE ==="
LANGUAGE_MARK_ES = "=== IDIOMA DEL PROMPT ==="
LANGUAGE_MARK_BOTH = "=== PROMPT LANGUAGE / IDIOMA DEL PROMPT ==="
LANGUAGE_END = "=== END PROMPT LANGUAGE ==="
_LEGACY_MARKS = (
    LANGUAGE_MARK,
    LANGUAGE_MARK_ES,
    LANGUAGE_MARK_BOTH,
    "=== END IDIOMA DEL PROMPT ===",
)

# Canonical codes → (label, header mark, mandate body)
_LANGUAGE_PACKS: dict[str, tuple[str, str, str]] = {
    "en": (
        "English only",
        LANGUAGE_MARK,
        "Speak to the player and write ALL narration, NPC dialogue, rules "
        "explanations, and questions in ENGLISH only.\n"
        "Stay in English for the whole session — including rules callouts "
        "and questions at the end of each turn.\n"
        "End turns with: What do you want to do next?",
    ),
    "es": (
        "Spanish only / Solo español",
        LANGUAGE_MARK_ES,
        "Habla con el jugador y escribe TODA la narración, diálogos de PNJ, "
        "explicaciones de reglas y preguntas en ESPAÑOL solamente.\n"
        "No uses inglés salvo citas breves de nombres propios del juego "
        "(clases, monstruos, títulos de manual).\n"
        "Termina cada turno con: ¿Qué quieres hacer ahora?",
    ),
    "both": (
        "English + Spanish (both)",
        LANGUAGE_MARK_BOTH,
        "Produce EVERY Game Master reply in BOTH English and Spanish.\n"
        "Structure each response exactly like this:\n"
        "**English:**\n"
        "(full narration, dialogue cues, rules callouts, and the question)\n"
        "\n"
        "**Español:**\n"
        "(the same content, complete — not a summary)\n"
        "\n"
        "Keep both halves faithful to each other. Rules numbers stay identical.\n"
        "End with both: What do you want to do next? / ¿Qué quieres hacer ahora?",
    ),
}

_ALIASES = {
    "en": "en",
    "english": "en",
    "eng": "en",
    "ingles": "en",
    "inglés": "en",
    "english only": "en",
    "solo ingles": "en",
    "solo inglés": "en",
    "es": "es",
    "spanish": "es",
    "espanol": "es",
    "español": "es",
    "spa": "es",
    "spanish only": "es",
    "solo espanol": "es",
    "solo español": "es",
    "spanish only / solo español": "es",
    "spanish only / solo espanol": "es",
    "both": "both",
    "bilingual": "both",
    "dual": "both",
    "en+es": "both",
    "es+en": "both",
    "english+spanish": "both",
    "spanish+english": "both",
    "english + spanish": "both",
    "english + español": "both",
    "english + spanish (both)": "both",
    "both — english + español": "both",
    "both — english + espanol": "both",
    "ambos — inglés + español": "both",
    "ambos — ingles + espanol": "both",
    "ambos — inglés + español (ambos)": "both",
}


def normalize_prompt_language(raw: Any) -> str:
    val = str(raw or "").strip().lower()
    if not val or val in ("__none__", "none"):
        return "en"
    if val in ("__random__", "random"):
        # Random among the three modes.
        import random

        return random.choice(("en", "es", "both"))
    # Strip dice / emoji prefixes that syncFormFromRolls may inject.
    if val.startswith("🎲"):
        val = val.lstrip("🎲").strip()
    if val in _ALIASES:
        return _ALIASES[val]
    # Soft match: contain english-only / solo inglés without spanish-only.
    if "english only" in val or "solo inglés" in val or "solo ingles" in val:
        if "spanish" not in val and "español" not in val and "espanol" not in val:
            return "en"
    if "solo español" in val or "solo espanol" in val or val.startswith("spanish only"):
        return "es"
    if "both" in val or "ambos" in val or "bilingual" in val:
        return "both"
    return "en"


def resolve_prompt_language(
    form_get: Callable[[str], Any] | Mapping[str, Any] | None = None,
) -> tuple[str, str]:
    """Return (code, label) from the posted Stories form."""
    raw = None
    if form_get is not None:
        if callable(form_get):
            raw = form_get("prompt_language")
        elif hasattr(form_get, "get"):
            raw = form_get.get("prompt_language")
    code = normalize_prompt_language(raw)
    label = _LANGUAGE_PACKS[code][0]
    return code, label


def format_language_block(code: str | None = None) -> str:
    code = normalize_prompt_language(code or "en")
    label, mark, body = _LANGUAGE_PACKS[code]
    return "\n".join(
        [
            mark,
            f"Mode: {label}",
            body,
            LANGUAGE_END,
        ]
    )


def strip_language_block(text: str) -> str:
    body = str(text or "")
    start = -1
    for mark in _LEGACY_MARKS:
        if mark.startswith("=== END"):
            continue
        i = body.find(mark)
        if i != -1 and (start == -1 or i < start):
            start = i
    if start == -1:
        return body
    end = body.find(LANGUAGE_END, start)
    legacy_end = body.find("=== END IDIOMA DEL PROMPT ===", start)
    if end == -1 or (legacy_end != -1 and legacy_end < end):
        end = legacy_end
        end_len = len("=== END IDIOMA DEL PROMPT ===") if end != -1 else 0
    else:
        end_len = len(LANGUAGE_END)
    if end == -1:
        return body[:start].rstrip()
    after = body[end + end_len :].lstrip("\n")
    before = body[:start].rstrip()
    if before and after:
        return before + "\n\n" + after
    return before or after


def apply_prompt_language_to_story(
    built: MutableMapping[str, Any],
    form_get: Callable[[str], Any] | Mapping[str, Any] | None = None,
    *,
    language: str | None = None,
) -> MutableMapping[str, Any]:
    """Inject / replace the language mandate near the top of every prompt field."""
    if not isinstance(built, dict):
        return built
    if language is not None:
        code = normalize_prompt_language(language)
        label = _LANGUAGE_PACKS[code][0]
    else:
        code, label = resolve_prompt_language(form_get)
    block = format_language_block(code)

    rolls = built.get("rolls")
    if not isinstance(rolls, dict):
        rolls = {}
        built["rolls"] = rolls
    rolls["prompt_language"] = {"n": code, "text": label}

    for key in ("text", "gm_prompt", "prompt"):
        raw = built.get(key)
        if not isinstance(raw, str) or not raw.strip():
            continue
        base = strip_language_block(raw).lstrip()
        # Put language FIRST so Gemini sees it before the long briefing.
        built[key] = (block + "\n\n" + base).strip() + "\n"

    if isinstance(built.get("gm_prompt"), str) and built["gm_prompt"].strip():
        if not (isinstance(built.get("text"), str) and built["text"].strip()):
            built["text"] = built["gm_prompt"]
    elif isinstance(built.get("text"), str) and built["text"].strip():
        if not (isinstance(built.get("gm_prompt"), str) and built["gm_prompt"].strip()):
            built["gm_prompt"] = built["text"]
    return built

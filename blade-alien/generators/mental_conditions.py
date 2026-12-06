"""Shared Mental Condition catalog for CoC, Delta Green, and Miami 86.

Used by character generators (dropdown + sheet persistence) and Stories GM
prompts (inject name + GM-facing blurb when a character is selected).
"""

from __future__ import annotations

import random
from typing import Any

NONE = "__NONE__"
RANDOM = "__RANDOM__"

# Category → short GM theme (from the brief) + disorders with GM-facing blurbs.
CATEGORIES: list[tuple[str, str, list[tuple[str, str]]]] = [
    (
        "Anxiety Disorders",
        "Excessive fear and worry that color perception, risk-taking, and social composure.",
        [
            (
                "Generalized Anxiety Disorder (GAD)",
                "Persistent free-floating worry; the character over-prepares, catastrophizes, and may freeze or over-control when plans slip.",
            ),
            (
                "Panic Disorder",
                "Sudden panic attacks (racing heart, dread, detachment); may flee scenes, misread threats, or avoid triggers that look like past attacks.",
            ),
            (
                "Phobia-Related Disorders (e.g. social anxiety)",
                "Specific or social fears drive avoidance, hesitation in crowds/authority, and skewed threat assessment around the feared stimulus.",
            ),
        ],
    ),
    (
        "Mood Disorders",
        "Mood swings or sustained lows that reshape drive, judgment, and interpersonal tone.",
        [
            (
                "Major Depressive Disorder (Depression)",
                "Low energy, anhedonia, and bleak self-talk; initiative and hope drop; self-care and bonds suffer under pressure.",
            ),
            (
                "Bipolar Disorder",
                "Cycling highs and lows; mania may bring reckless confidence and poor sleep, depression the opposite — both warp risk calculus.",
            ),
            (
                "Cyclothymic Disorder",
                "Chronic milder mood swings; irritability and uneven reliability that fray teamwork without full manic/depressive breaks.",
            ),
        ],
    ),
    (
        "Schizophrenia Spectrum and Psychotic Disorders",
        "Reality disruption — perception and belief can detach from shared consensus.",
        [
            (
                "Schizophrenia",
                "Hallucinations, delusions, or disorganized thought may intrude; distinguish Mythos/Unnatural phenomena from clinical symptoms carefully.",
            ),
            (
                "Schizoaffective Disorder",
                "Psychotic features plus mood episodes; reality breaks and affective storms can stack under stress or sleep loss.",
            ),
        ],
    ),
    (
        "Neurodevelopmental Disorders",
        "Patterns rooted in early development that shape attention, sensory load, and social processing.",
        [
            (
                "Attention-Deficit/Hyperactivity Disorder (ADHD)",
                "Attention drift, impulsivity, or hyperfocus; details and waiting hit hard, but urgency and novelty can unlock peak performance.",
            ),
            (
                "Autism Spectrum Disorder (ASD)",
                "Sensory overload, literal communication, and routine needs; strong pattern-spotting; social subtext and sudden change are costly.",
            ),
        ],
    ),
    (
        "Trauma- and Stressor-Related Disorders",
        "Trauma and stress leave lasting hypervigilance, flashbacks, or adjustment cracks.",
        [
            (
                "Post-Traumatic Stress Disorder (PTSD)",
                "Intrusive memories, hyperarousal, avoidance of reminders; combat, interrogation, or sudden violence can trigger shutdown or overreaction.",
            ),
            (
                "Adjustment Disorders",
                "Outsized distress after a recent upheaval; coping lags behind the new normal until supports or time catch up.",
            ),
        ],
    ),
    (
        "Obsessive-Compulsive and Related Disorders",
        "Obsessions and/or compulsions that steal time and bend behavior around rituals or fixations.",
        [
            (
                "Obsessive-Compulsive Disorder (OCD)",
                "Intrusive thoughts and neutralizing rituals; interrupted rituals spike anxiety; contamination/checking themes often surface in field work.",
            ),
            (
                "Hoarding Disorder",
                "Inability to discard; cluttered safehouses, evidence bags, or personal kits; parting with 'needed' items causes acute distress.",
            ),
            (
                "Body Dysmorphic Disorder",
                "Preoccupation with perceived flaws; mirror-checking, concealment, or social withdrawal that can compromise covers and composure.",
            ),
        ],
    ),
    (
        "Personality Disorders",
        "Enduring personality patterns that shape relationships, boundaries, and crisis behavior.",
        [
            (
                "Borderline Personality Disorder (BPD)",
                "Intense attachment fears, rapid mood shifts, and black-and-white views of allies; abandonment or rejection can destabilize the scene.",
            ),
            (
                "Antisocial Personality Disorder",
                "Low empathy, rule-breaking ease, and charm used instrumentally; useful for infiltration, risky for trust and collateral.",
            ),
        ],
    ),
    (
        "Feeding and Eating Disorders",
        "Eating disturbances that affect stamina, secrecy, and body-focused stress.",
        [
            (
                "Anorexia Nervosa",
                "Severe restriction and body control; fatigue, irritability, and secrecy around food; physical limits may hit mid-op.",
            ),
            (
                "Bulimia Nervosa",
                "Binge–purge cycles under stress; shame, dehydration, and scheduling secrecy that complicate stakeouts and travel.",
            ),
            (
                "Binge-Eating Disorder",
                "Recurrent binge episodes without compensatory purge; stress-eating, guilt, and energy crashes after high-pressure scenes.",
            ),
        ],
    ),
    (
        "Dissociative Disorders",
        "Dissociative disruption — identity, memory, or sense of self can fragment under strain.",
        [
            (
                "Dissociative Identity Disorder (DID)",
                "Distinct identity states may surface under stress; memory gaps and sudden shifts in voice/skill priorities are possible.",
            ),
            (
                "Depersonalization-Derealization Disorder",
                "World or self feels unreal/detached; emotional numbing and delayed reactions — easy to misread as calm or Mythos influence.",
            ),
        ],
    ),
]

# Flat lookup: condition name → (category, blurb)
BY_NAME: dict[str, tuple[str, str]] = {
    name: (category, blurb)
    for category, _theme, items in CATEGORIES
    for name, blurb in items
}

ALL_NAMES: list[str] = list(BY_NAME.keys())


def public_lists() -> dict[str, Any]:
    """Template/context payload for dropdowns."""
    return {
        "categories": [
            {
                "name": category,
                "theme": theme,
                "conditions": [{"name": n, "blurb": b} for n, b in items],
            }
            for category, theme, items in CATEGORIES
        ],
        "names": list(ALL_NAMES),
        "none": NONE,
        "random": RANDOM,
    }


def resolve(choice: str | None, *, default: str = NONE) -> str:
    """Resolve form value to a condition name, or '' for None.

    - None / '' use *default* (usually NONE).
    - __NONE__ → ''
    - __RANDOM__ → random condition from the catalog
    - exact catalog name → that name
    - unknown string → treated as RANDOM (so typos still produce a valid save)
    """
    raw = (choice if choice is not None else default) or default
    raw = str(raw).strip()
    if raw in ("", NONE, "None", "none"):
        return ""
    if raw == RANDOM:
        return random.choice(ALL_NAMES)
    if raw in BY_NAME:
        return raw
    return random.choice(ALL_NAMES)


def info(name: str) -> tuple[str, str, str]:
    """Return (name, category, blurb) or ('', '', '') if blank/unknown."""
    if not name or name not in BY_NAME:
        return "", "", ""
    category, blurb = BY_NAME[name]
    return name, category, blurb


def apply_to_sheet(sheet: dict[str, Any], choice: str | None) -> str:
    """Resolve choice, write sheet keys, return resolved name ('' if None)."""
    name = resolve(choice, default=NONE)
    category, blurb = ("", "")
    if name:
        category, blurb = BY_NAME[name]
    sheet["Mental_Condition"] = name
    sheet["mental_condition"] = name
    sheet["Mental_Condition_Category"] = category
    sheet["mental_condition_category"] = category
    sheet["Mental_Condition_Description"] = blurb
    sheet["mental_condition_description"] = blurb
    return name


def notes_lines(name: str) -> list[str]:
    """Human-readable dossier lines (empty if None)."""
    resolved, category, blurb = info(name)
    if not resolved:
        return []
    return [
        f"Mental Condition: {resolved} ({category})",
        f"GM note — {blurb}",
    ]


def append_notes(notes: str | list[str], name: str) -> str | list[str]:
    """Append mental-condition lines to notes; preserve type."""
    extra = notes_lines(name)
    if not extra:
        return notes
    if isinstance(notes, list):
        return notes + extra
    block = "\n".join(extra)
    if not notes:
        return block
    return notes.rstrip() + "\n" + block


def prompt_block(sheet: dict[str, Any] | None, *, indent: str = "  ") -> str:
    """Labeled GM-prompt block, or '' if None/blank.

    Looks up the live catalog blurb by name; falls back to sheet description.
    """
    if not isinstance(sheet, dict):
        return ""
    name = ""
    for key in ("Mental_Condition", "mental_condition"):
        val = sheet.get(key)
        if val is not None and str(val).strip() and str(val).strip().lower() not in ("none",):
            name = str(val).strip()
            break
    if not name or name in (NONE,):
        return ""
    resolved, category, blurb = info(name)
    if not resolved:
        # Custom / legacy text still gets a block
        resolved = name
        category = str(sheet.get("Mental_Condition_Category") or sheet.get("mental_condition_category") or "").strip()
        blurb = str(
            sheet.get("Mental_Condition_Description")
            or sheet.get("mental_condition_description")
            or "Roleplay this condition's impact on stress, judgment, and relationships."
        ).strip()
    lines = [
        f"{indent}* MENTAL CONDITION (from Characters sheet — use this; do not invent a substitute):",
        f"{indent}  - Condition: {resolved}" + (f" [{category}]" if category else ""),
        f"{indent}  - GM context: {blurb}",
        f"{indent}  Let this color roleplay, stress responses, and interpersonal friction. Do not diagnose at the table; do not override player agency.",
    ]
    return "\n".join(lines)


def sync_sheet_from_form(sheet: dict[str, Any]) -> None:
    """Re-resolve description/category after a sheet edit posts Mental_Condition."""
    raw = sheet.get("Mental_Condition") or sheet.get("mental_condition") or ""
    if not str(raw).strip() or str(raw).strip().lower() in ("none", NONE):
        apply_to_sheet(sheet, NONE)
        return
    # Exact catalog match only — don't randomize on edit typos
    name = str(raw).strip()
    if name in BY_NAME:
        apply_to_sheet(sheet, name)
    else:
        sheet["Mental_Condition"] = name
        sheet["mental_condition"] = name

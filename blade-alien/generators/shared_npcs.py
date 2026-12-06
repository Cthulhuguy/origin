"""Real Life NPCs — shared cross-game NPCs for every game's Stories & Characters.

Dewey (Dewy), Anton, Martin, Jose Hernandez, Michael Florez, and Ana Trujillo
appear in their own dedicated "Real Life NPCs" dropdown across all games (as well
as under every game's Party NPC / Rival optgroups and the Characters page).
Each carries a FIXED IDENTITY & GM PLAYBOOK mandate that Gemini must run
accurately and never soften.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Optional

REAL_NPC_SLOTS = 3
REAL_NPC_FIELD_KEYS: tuple[str, ...] = tuple(f"real_npc_{i}" for i in range(1, REAL_NPC_SLOTS + 1))

# ---------------------------------------------------------------------------
# Dewey (Dewy)
# ---------------------------------------------------------------------------

DEWEY = {
    "token": "shared:Dewey",
    "shared_id": "dewey",
    "name": "Dewey",
    "label": "Dewey (Dewy) — tiny know-it-all (never helpful)",
    "appearance": (
        "Tiny East Asian man; looks barely out of his twenties but is actually 50. "
        "Neat, slight, youthful face that fools strangers — until he opens his mouth."
    ),
    "age": "50 (looks ~25)",
    "career": "Know-it-all hanger-on",
    "health": "fragile / unimpressive",
    "stress": "high (drama)",
    "personality": [
        "Drama queen — overreacts, milks every slight, turns molehills into operas.",
        "Gossips — cannot keep a secret; spreads rumors and private details for attention.",
        "Condescending — talks down to everyone; corrects people mid-sentence.",
        "Know-it-all and pretentious — name-drops, lectures, insists he already knew.",
    ],
    "how_to_run": (
        "Voice & Mannerisms: clipped,nasally-superior lecturing tone, sighs loudly before "
        "correcting trivial details, drops names nobody asked about, whispers 'confidential' "
        "gossip within ten seconds of hearing it. In scenes, have him interrupt tense planning "
        "with useless pedantry, complain dramatically about minor discomforts, and accidentally "
        "leak sensitive party business to nearby ears."
    ),
    "mandate_extra": (
        "CRITICAL — NEVER USEFUL HELP: Dewey will ALWAYS fail to be good help. "
        "He offers advice that wastes time, steals the spotlight, freezes when useful, "
        "or makes the problem worse. Do not let him solve a real obstacle, land a clutch "
        "roll that saves the party, or provide reliable expertise when it matters. "
        "He can still talk, gossip, and get in the way."
    ),
    "aliases": (
        "dewey",
        "dewy",
        "shared:dewey",
        "shared:dewy",
        "__dewey__",
        "__dewy__",
        "shared:Dewey",
        "shared:Dewy",
    ),
    "pack_flag": "dewey",
}

# ---------------------------------------------------------------------------
# Anton
# ---------------------------------------------------------------------------

ANTON = {
    "token": "shared:Anton",
    "shared_id": "anton",
    "name": "Anton",
    "label": "Anton — gorilla-shaped hustler (delusional / lazy / rip-off)",
    "appearance": (
        "Gorilla-shaped man — broad, heavy, unkempt. Light brown skin, curly hair, "
        "clothes that look slept in. Takes up space like he owns the room even when broke."
    ),
    "age": "adult",
    "career": "Self-declared businessman (unemployed)",
    "health": "sturdy but soft from laziness",
    "stress": "low until someone calls his bluff",
    "personality": [
        "Extremely smart — genuinely sharp — but insane; believes he is the smartest man on the planet.",
        "Talks business jargon constantly in a way that proves he has no idea what he is talking about.",
        "Always late for a 'meeting' he invented — he has no job and is broke.",
        "Delusional about status, wealth, and genius; will lecture anyone within earshot.",
        "Extremely lazy — schemes and talk over effort; avoids real work at all costs.",
        "ALWAYS tries to rip you off somehow — a bad deal, a 'loan', a cut of the take, a fake invoice.",
    ],
    "how_to_run": (
        "Voice & Mannerisms: sprawls across chairs, checks his watch claiming he has a huge "
        "'stakeholder sit-down' in twenty minutes (he has nowhere to be), strings together "
        "absurd pseudo-corporate buzzwords ('equity leverage', 'vertical liquidity', 'finder's "
        "retainer') that make zero sense, and demands 30% upfront for doing nothing while "
        "making the PCs carry everything heavy."
    ),
    "mandate_extra": (
        "CRITICAL — ANTON ALWAYS TRIES TO RIP YOU OFF: every favor, tip, introduction, "
        "or 'business opportunity' has a hook. He is smart enough to invent convincing nonsense "
        "and insane enough to believe it. He is extremely lazy — he will not do hard work, "
        "scout danger, or take a real risk for the party. Do not let him become a reliable "
        "strategist or honest partner. Keep the delusion, the fake meetings, and the hustle."
    ),
    "aliases": ("anton", "shared:anton", "__anton__", "shared:Anton"),
    "pack_flag": "anton",
}

# ---------------------------------------------------------------------------
# Martin
# ---------------------------------------------------------------------------

MARTIN = {
    "token": "shared:Martin",
    "shared_id": "martin",
    "name": "Martin",
    "label": "Martin — Geico-lookalike yes-man (ass-kisser)",
    "appearance": (
        "Skinny Black man whose look oddly recalls a Geico mascot — lanky frame, "
        "big expressive eyes, ready smile. Soft posture; always angled toward whoever "
        "is currently important in the room."
    ),
    "age": "adult",
    "career": "Professional ass-kisser / hanger-on",
    "health": "wiry / unthreatening",
    "stress": "spikes only when he cannot agree with everyone",
    "personality": [
        "Super nice — warm, smiling, never the one to start a fight.",
        "All he does is kiss everyone's ass — flatters, agrees, mirrors whoever has power.",
        "Will praise both sides of an argument if both are present.",
        "Avoids taking a real stand; his loyalty is to whoever is listening right now.",
    ],
    "how_to_run": (
        "Voice & Mannerisms: nodding eagerly before the speaker even finishes a sentence, "
        "beaming with theatrical admiration ('That's genius, man, nobody thinks like you!'), "
        "then turning two seconds later to tell the opposing NPC the exact same thing. "
        "When danger hits or someone demands loyalty, Martin nervously agrees with whoever "
        "looks scarier."
    ),
    "mandate_extra": (
        "CRITICAL — MARTIN ONLY KISSES ASS: he is genuinely nice and never useful as a spine. "
        "He flatters PCs, NPCs, and rivals alike. Do not let him give hard truths, pick a side "
        "that costs him, or refuse a powerful person. His whole move is agreement and praise."
    ),
    "aliases": ("martin", "shared:martin", "__martin__", "shared:Martin"),
    "pack_flag": "martin",
}

# ---------------------------------------------------------------------------
# Ana Trujillo
# ---------------------------------------------------------------------------

ANA_TRUJILLO = {
    "token": "shared:Ana Trujillo",
    "shared_id": "ana_trujillo",
    "name": "Ana Trujillo",
    "label": "Ana Trujillo — mean, smug armchair psychoanalyst (thinks she's superior)",
    "appearance": (
        "Fat woman with a raised chin and a withering, judgmental stare — "
        "sizes everyone up like they are beneath her."
    ),
    "age": "adult",
    "career": "Self-appointed psychoanalyst / snob",
    "health": "heavy-set / unhurried",
    "stress": "smug until her ego is bruised",
    "personality": [
        "Mean, bitchy streak — sharp-tongued, catty, dismissive, quick to belittle people.",
        "Thinks she is better than everyone around her — acts openly superior to allies and strangers alike.",
        "Always trying to psychoanalyze everyone — unsolicited diagnoses of 'projection', 'insecurity', 'trauma', and hidden motives mid-scene.",
        "Turns every disagreement into a condescending lecture about what is 'really wrong' with the other person.",
    ],
    "how_to_run": (
        "Voice & Mannerisms: slow, pitying smirk, folded arms, cutting people off to tell them "
        "'Isn't it fascinating how defensive you get when your inadequacy is exposed?' Treats "
        "every PC plan, fear, or question as a symptom of childhood baggage while refusing to "
        "admit a single flaw of her own."
    ),
    "mandate_extra": (
        "CRITICAL — ANA TRUJILLO IDENTITY: keep her mean, openly superior, and constantly "
        "psychoanalyzing everyone around her to their faces. She believes she is smarter and "
        "above the entire room. Never soften her into a warm, humble, or supportive listener."
    ),
    "aliases": (
        "ana",
        "ana trujillo",
        "ana_trujillo",
        "shared:ana",
        "shared:ana trujillo",
        "shared:ana_trujillo",
        "__ana_trujillo__",
        "shared:Ana Trujillo",
    ),
    "pack_flag": "ana_trujillo",
}

# ---------------------------------------------------------------------------
# Michael Florez
# ---------------------------------------------------------------------------

MICHAEL_FLOREZ = {
    "token": "shared:Michael Florez",
    "shared_id": "michael_florez",
    "name": "Michael Florez",
    "label": "Michael Florez — muscular, bossy, crazy schemer (sleazy / boundary-crossing)",
    "appearance": (
        "Muscular, imposing frame; stands too close, crowds people's space, "
        "carries himself like he expects everyone in the room to submit."
    ),
    "age": "adult",
    "career": "Bossy muscle / unhinged schemer",
    "health": "muscular / intimidating",
    "stress": "volatile / crazy",
    "personality": [
        "Muscular and physically imposing — uses his build to intimidate and crowd others.",
        "Bossy and dominant — barks orders, demands control of the group, hates being told no.",
        "Crazy — volatile, unhinged impulses, escalates tension for ego or dominance.",
        "Always trying to scheme — runs angles, side-plots, power grabs, and shady back-room plays.",
        "Sleazy, creepy, and predatory — crosses personal boundaries, leers, corners people, and acts coercive when he thinks he has leverage.",
    ],
    "how_to_run": (
        "Voice & Mannerisms: steps inside people's personal space, points a finger in chests, "
        "snaps orders as if he's already boss of the crew, pitches reckless back-door schemes to "
        "cut out allies, and gives off an immediate, skin-crawling sleazy vibe whenever he thinks "
        "someone is isolated or owes him."
    ),
    "mandate_extra": (
        "CRITICAL — MICHAEL FLOREZ IDENTITY: play him as muscular, bossy, dominant, crazy, "
        "and constantly scheming, with an unsettling, sleazy, boundary-violating menace that "
        "puts people on edge (keep scenes non-graphic; let PCs confront, check, or shut him down "
        "in play). Never soften him into a polite or trustworthy team player."
    ),
    "aliases": (
        "michael",
        "michael florez",
        "michael_florez",
        "shared:michael",
        "shared:michael florez",
        "shared:michael_florez",
        "__michael_florez__",
        "shared:Michael Florez",
    ),
    "pack_flag": "michael_florez",
}

# ---------------------------------------------------------------------------
# Jose Hernandez
# ---------------------------------------------------------------------------

JOSE_HERNANDEZ = {
    "token": "shared:Jose Hernandez",
    "shared_id": "jose_hernandez",
    "name": "Jose Hernandez",
    "label": "Jose Hernandez — chubby, strong, light-hearted mechanic / fixer",
    "appearance": (
        "Chubby build — heavy around the middle, broad-shouldered, thick forearms, "
        "calloused mechanic's hands, and an easy, warm grin."
    ),
    "age": "adult",
    "career": "Handyman / mechanic / fixer",
    "health": "chubby but physically strong",
    "stress": "steady / light-hearted",
    "gear": "Well-worn tool kit, wrenches, multi-tool, tape, wire, spare parts",
    "skills": {
        "Repair_Mechanics": "skilled (can fix broken gear, engines, doors, and rigs)",
        "Tools": "savvy",
        "Physical_Strength": "strong (heavy lifting, prying, hauling)",
    },
    "personality": [
        "Chubby build, but genuinely strong physically — pulls real weight when muscle or heavy lifting is needed.",
        "Light-hearted — warm humor, easygoing, keeps morale up without cruelty.",
        "Tool-savvy — knows his way around tools, engines, wiring, locks, and makeshift repairs.",
        "Can fix things — reliably repairs broken gear, vehicles, doors, or machinery when given tools and a moment to work.",
    ],
    "how_to_run": (
        "Voice & Mannerisms: wipes grease on a rag, chuckles warmly at tense moments without "
        "mocking anyone, eyeballs broken mechanisms ('Give me five minutes and a wrench, I got "
        "this'), and surprises enemies who underestimate his chubby frame with real, heavy-lifting "
        "strength."
    ),
    "mandate_extra": (
        "CRITICAL — JOSE HERNANDEZ IDENTITY: keep him chubby yet physically strong, "
        "light-hearted, and genuinely tool-savvy. Unlike dead-weight hangers-on, Jose "
        "CAN actually fix things and hold his own physically when repairs, jury-rigging, "
        "or muscle are called for (still use the game's normal dice rolls when appropriate)."
    ),
    "aliases": (
        "jose",
        "jose hernandez",
        "jose_hernandez",
        "shared:jose",
        "shared:jose hernandez",
        "shared:jose_hernandez",
        "__jose_hernandez__",
        "shared:Jose Hernandez",
    ),
    "pack_flag": "jose_hernandez",
}

SHARED_NPCS: tuple[dict[str, Any], ...] = (
    DEWEY,
    ANTON,
    MARTIN,
    ANA_TRUJILLO,
    MICHAEL_FLOREZ,
    JOSE_HERNANDEZ,
)
_BY_ID = {str(n["shared_id"]): n for n in SHARED_NPCS}
_BY_ALIAS: dict[str, dict[str, Any]] = {}
for _npc in SHARED_NPCS:
    for _alias in _npc["aliases"]:
        _BY_ALIAS[str(_alias).strip().lower()] = _npc


def fixed_notes(npc: dict[str, Any]) -> str:
    name = str(npc["name"]).upper()
    lines = [
        f"{name} — REAL LIFE NPC FIXED IDENTITY (always use exactly; never rewrite or soften):",
        f"Role: {npc['career']} | Build/Health: {npc.get('health', 'ordinary')} | Composure: {npc.get('stress', 'ordinary')}",
        f"Appearance: {npc['appearance']}",
        "Personality:",
        *[f"  - {line}" for line in npc["personality"]],
    ]
    if npc.get("gear"):
        lines.append(f"Signature Gear: {npc['gear']}")
    if npc.get("how_to_run"):
        lines.append(f"How to Run {npc['name']} at the Table: {npc['how_to_run']}")
    lines.append(str(npc["mandate_extra"]))
    return "\n".join(lines)


# Back-compat exports used by dewey_npc shim / older call sites.
DEWEY_NOTES = fixed_notes(DEWEY)
TOKEN = DEWEY["token"]
SHARED_ID = DEWEY["shared_id"]
NAME = DEWEY["name"]
APPEARANCE = DEWEY["appearance"]
PERSONALITY_LINES = list(DEWEY["personality"])
HELP_RULE = DEWEY["mandate_extra"]


def catalog_options() -> list[dict[str, str]]:
    """Dropdown options for Real Life NPCs / Party NPC / Rival selects."""
    return [{"value": str(n["token"]), "label": str(n["label"])} for n in SHARED_NPCS]


def public_lists() -> dict[str, Any]:
    """Template context for the cross-game Real Life NPCs dropdowns."""
    return {
        "slot_keys": list(REAL_NPC_FIELD_KEYS),
        "options": [
            {
                "id": str(n["shared_id"]),
                "value": str(n["token"]),
                "name": str(n["name"]),
                "label": str(n["label"]),
            }
            for n in SHARED_NPCS
        ],
    }


def catalog_option() -> dict[str, str]:
    """Dewey-only option (back-compat). Prefer catalog_options()."""
    return {"value": str(DEWEY["token"]), "label": str(DEWEY["label"])}


def lookup(raw: str | None) -> dict[str, Any] | None:
    val = str(raw or "").strip()
    if not val:
        return None
    low = val.lower()
    return _BY_ID.get(low) or _BY_ALIAS.get(low)


def is_shared_token(raw: str | None) -> bool:
    return lookup(raw) is not None


def is_dewey_token(raw: str | None) -> bool:
    npc = lookup(raw)
    return bool(npc and npc["shared_id"] == "dewey")


def generate(game_key: str = "", *, shared_id: str | None = None, raw: str | None = None) -> dict[str, Any]:
    """Build a Real Life NPC pack for any Stories or Characters game."""
    npc = None
    if shared_id:
        npc = _BY_ID.get(str(shared_id).strip().lower())
    if npc is None and raw is not None:
        npc = lookup(raw)
    if npc is None:
        npc = DEWEY
    notes = fixed_notes(npc)
    career = str(npc["career"])
    sheet: dict[str, Any] = {
        "Name": npc["name"],
        "Appearance": npc["appearance"],
        "Age": npc.get("age") or "adult",
        "Personality": "; ".join(npc["personality"]),
        "Role": career,
        "Notes": notes,
        "attr_Appearance": npc["appearance"],
    }
    if npc.get("gear"):
        sheet["Gear"] = str(npc["gear"])
    for sk_key, sk_val in (npc.get("skills") or {}).items():
        sheet[f"skill_{sk_key}"] = str(sk_val)
    pack: dict[str, Any] = {
        "name": npc["name"],
        "game": game_key or "Shared",
        "char_type": "NPC",
        "career": career,
        "health": npc.get("health") or "ordinary",
        "stress": npc.get("stress") or "ordinary",
        "notes": notes,
        "sheet": sheet,
        "class_choice": npc["name"],
        "shared_id": npc["shared_id"],
        "from_shared": True,
        npc["pack_flag"]: True,
    }
    return pack


def ensure_shared_notes(pack: dict[str, Any] | None) -> dict[str, Any] | None:
    """Guarantee Real Life NPC packs always carry the fixed notes block."""
    if not pack:
        return pack
    shared_id = str(pack.get("shared_id") or "").strip().lower()
    npc = _BY_ID.get(shared_id) if shared_id else None
    if npc is None:
        for candidate in SHARED_NPCS:
            if pack.get(candidate["pack_flag"]):
                npc = candidate
                break
    if npc is None:
        name = str(pack.get("name") or "").strip().lower()
        npc = _BY_ID.get(name) or _BY_ALIAS.get(name)
    if npc is None:
        return pack

    out = dict(pack)
    notes_block = fixed_notes(npc)
    out["name"] = npc["name"]
    out["shared_id"] = npc["shared_id"]
    out[npc["pack_flag"]] = True
    out["from_shared"] = True
    marker = "FIXED IDENTITY"
    notes = str(out.get("notes") or "")
    if marker not in notes:
        out["notes"] = (notes_block + ("\n\n" + notes if notes.strip() else "")).strip()
    elif not notes.strip().startswith(f"{str(npc['name']).upper()} —"):
        out["notes"] = notes_block
    sheet = dict(out.get("sheet") or {})
    sheet["Appearance"] = npc["appearance"]
    sheet["Age"] = npc.get("age") or "adult"
    sheet["Personality"] = "; ".join(npc["personality"])
    if npc.get("gear") and not sheet.get("Gear"):
        sheet["Gear"] = str(npc["gear"])
    for sk_key, sk_val in (npc.get("skills") or {}).items():
        sheet.setdefault(f"skill_{sk_key}", str(sk_val))
    sheet["Notes"] = out["notes"]
    out["sheet"] = sheet
    return out


def ensure_dewey_notes(pack: dict[str, Any] | None) -> dict[str, Any] | None:
    """Back-compat wrapper — ensures notes for any shared NPC pack."""
    return ensure_shared_notes(pack)


def append_mandate(lines: list[str], pack: dict[str, Any]) -> None:
    """Restate the fixed identity after a sheet block when this is a shared NPC."""
    pack = ensure_shared_notes(pack) or pack
    shared_id = str(pack.get("shared_id") or "").strip().lower()
    npc = _BY_ID.get(shared_id)
    if npc is None:
        return
    notes = fixed_notes(npc)
    label = str(npc["name"]).upper()
    lines.append(f"  * {label} MANDATE (mandatory every time they are selected):")
    for note_line in notes.splitlines():
        lines.append(f"    {note_line}")


def resolve_real_life_slots(
    raw_choices: list[str | None],
    *,
    rng: random.Random | None = None,
) -> list[dict[str, Any]]:
    """Resolve real_npc_1..3 into unique Real Life NPC records."""
    r = rng or random
    picked: list[dict[str, Any]] = []
    used_ids: set[str] = set()
    pending_random = 0

    for raw in (raw_choices or [])[:REAL_NPC_SLOTS]:
        val = str(raw or "").strip()
        if not val or val in ("__NONE__", "None", "none"):
            continue
        if val in ("__RANDOM__", "Random", "random"):
            pending_random += 1
            continue
        npc = lookup(val)
        if npc and str(npc["shared_id"]) not in used_ids:
            used_ids.add(str(npc["shared_id"]))
            picked.append(npc)

    for _ in range(pending_random):
        pool = [n for n in SHARED_NPCS if str(n["shared_id"]) not in used_ids]
        if not pool:
            pool = list(SHARED_NPCS)
        choice = r.choice(pool)
        used_ids.add(str(choice["shared_id"]))
        picked.append(choice)

    return picked


def apply_real_life_npcs_to_story(
    built: dict[str, Any],
    *,
    form_get: Optional[Callable[[str], Optional[str]]] = None,
    game: Optional[str] = None,
) -> dict[str, Any]:
    """Stamp selected / random Real Life NPCs (real_npc_1..3) into the GM prompt."""
    if not isinstance(built, dict) or form_get is None:
        return built
    choices = [
        form_get(k) if callable(form_get) else form_get.get(k)
        for k in REAL_NPC_FIELD_KEYS
    ]
    r = random
    slot_map: dict[str, dict[str, Any]] = {}
    used_ids: set[str] = set()
    pending_slots: list[str] = []
    for k, raw in zip(REAL_NPC_FIELD_KEYS, choices):
        val = str(raw or "").strip()
        if not val or val in ("__NONE__", "None", "none"):
            continue
        if val in ("__RANDOM__", "Random", "random"):
            pending_slots.append(k)
            continue
        npc = lookup(val)
        if npc and str(npc["shared_id"]) not in used_ids:
            used_ids.add(str(npc["shared_id"]))
            slot_map[k] = npc
    for k in pending_slots:
        pool = [n for n in SHARED_NPCS if str(n["shared_id"]) not in used_ids] or list(SHARED_NPCS)
        choice = r.choice(pool)
        used_ids.add(str(choice["shared_id"]))
        slot_map[k] = choice

    resolved = [slot_map[k] for k in REAL_NPC_FIELD_KEYS if k in slot_map]
    if not resolved:
        return built

    built["real_life_npcs"] = [
        {"id": str(n["shared_id"]), "name": str(n["name"]), "label": str(n["label"])}
        for n in resolved
    ]
    rolls = built.setdefault("rolls", {})
    if isinstance(rolls, dict):
        for k in REAL_NPC_FIELD_KEYS:
            if k in slot_map:
                n = slot_map[k]
                rolls[k] = {
                    "n": str(n["token"]),
                    "id": str(n["shared_id"]),
                    "text": str(n["label"]),
                    "v": str(n["label"]),
                }

    gname = (game or built.get("game") or "this game").strip()
    lines: list[str] = [
        "=== REAL LIFE NPCs (SELECTED FOR THIS STORY) ===",
        (
            f"Rules & Setting Framing: Integrate every Real Life NPC below into {gname} using "
            f"{gname}'s own core rules, setting dress, and mechanics — while keeping their "
            "exact name, physical appearance, personality flaws, speech patterns, and behavioral "
            "mandates 100% intact. Never rewrite, sanitize, or turn dead-weight/toxic traits "
            "into generic heroic competence."
        ),
        "",
    ]
    for idx, npc in enumerate(resolved, start=1):
        lines.append("=" * 72)
        lines.append(f"REAL LIFE NPC {idx}: {npc['name']} ({npc['career']})")
        lines.append("=" * 72)
        lines.append(fixed_notes(npc))
        lines.append("")

    block = "\n".join(lines).rstrip()
    marker = "=== REAL LIFE NPCs (SELECTED FOR THIS STORY) ==="

    def _stamp(txt: str) -> str:
        if marker in txt:
            return txt
        voice = "=== TABLE VOICE (EVERY GAME) ==="
        sel_mark = "=== STORY SELECTIONS (LOCKED FORM CHOICES) ==="
        if sel_mark in txt:
            return txt.replace(sel_mark, block + "\n\n" + sel_mark, 1)
        if voice in txt:
            return txt.replace(voice, block + "\n\n" + voice, 1)
        return txt.rstrip() + "\n\n" + block + "\n"

    stamped_any = False
    for key in ("text", "gm_prompt", "prompt", "body"):
        val = built.get(key)
        if isinstance(val, str) and val.strip():
            built[key] = _stamp(val)
            stamped_any = True
    if not stamped_any:
        built["text"] = block + "\n"
    return built

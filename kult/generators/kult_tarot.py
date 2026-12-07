"""Three-deck tarot for Blade Alien — Golden Dawn, Thoth, and Traditional.

Readings persist in tarot_readings and stamp into Alien / Blade Runner GM
prompts with the same TABLE VOICE mandate as every other ledger game.
Meanings are short working notes, not copyrighted book text.
"""

from __future__ import annotations

import json
import random
from typing import Any, Optional

from generators.gm_voice import stamp_prompt

DECK_IDS = ("golden_dawn", "thoth", "traditional")

DECK_META = {
    "golden_dawn": {
        "id": "golden_dawn",
        "name": "Golden Dawn",
        "short": "Hermetic Order of the Golden Dawn",
        "blurb": (
            "Golden Dawn titles and numbering: Justice is VIII, Strength is XI. "
            "Courts are King, Queen, Prince, Princess. Elemental dignity colors "
            "how neighboring cards strengthen, weaken, or sit neutral. Reversals "
            "are ill-dignified: blocked, excessive, or turned inward."
        ),
        "suits": ("Wands", "Cups", "Swords", "Pentacles"),
        "courts": ("King", "Queen", "Prince", "Princess"),
        "justice_is_8": True,
        "element_rule": "Fire friendly with Air; Water friendly with Earth. Fire hostile to Water; Air hostile to Earth. Other pairs neutral.",
    },
    "thoth": {
        "id": "thoth",
        "name": "Thoth",
        "short": "Crowley–Harris Thoth",
        "blurb": (
            "Thoth titles stay Thoth: Magus, Adjustment, Fortune, Lust, Art, "
            "Aeon, Universe. Courts are Knight, Queen, Prince, Princess. Suits "
            "are Wands, Cups, Swords, Disks. Upright is well-dignified; reversed "
            "is ill-dignified. Never rename a card into Rider–Waite."
        ),
        "suits": ("Wands", "Cups", "Swords", "Disks"),
        "courts": ("Knight", "Queen", "Prince", "Princess"),
        "justice_is_8": True,
        "element_rule": "Fire friendly with Air; Water friendly with Earth. Fire hostile to Water; Air hostile to Earth. Other pairs neutral.",
    },
    "traditional": {
        "id": "traditional",
        "name": "Traditional",
        "short": "Rider–Waite–Smith",
        "blurb": (
            "Traditional Rider–Waite–Smith names and numbering: Strength is VIII, "
            "Justice is XI. Courts are Page, Knight, Queen, King. Suits are Wands, "
            "Cups, Swords, Pentacles. Reversals invert or delay the upright counsel."
        ),
        "suits": ("Wands", "Cups", "Swords", "Pentacles"),
        "courts": ("Page", "Knight", "Queen", "King"),
        "justice_is_8": False,
        "element_rule": "Wands Fire, Cups Water, Swords Air, Pentacles Earth. Reversals delay, invert, or interiorize the upright meaning.",
    },
}

SPREADS = [
    {
        "id": "one",
        "name": "One-card oracle",
        "count": 1,
        "positions": [{"id": "oracle", "label": "The Oracle", "ask": "What force is already in the room?"}],
    },
    {
        "id": "three",
        "name": "Three-card work",
        "count": 3,
        "positions": [
            {"id": "root", "label": "The Root", "ask": "What was already true before the question?"},
            {"id": "work", "label": "The Work", "ask": "Where does will meet friction now?"},
            {"id": "crown", "label": "The Crown", "ask": "What counsel remains if the cards below are faced honestly?"},
        ],
    },
    {
        "id": "five",
        "name": "Five-card GM influence",
        "count": 5,
        "positions": [
            {"id": "center", "label": "1 · Core", "ask": "What is the heart of this session's pressure?"},
            {"id": "left", "label": "2 · Left", "ask": "What past or hidden cause is already in play?"},
            {"id": "top", "label": "3 · Top", "ask": "What higher force, faction, or fate leans on the table?"},
            {"id": "right", "label": "4 · Right", "ask": "What approaches — ally, threat, or complication?"},
            {"id": "bottom", "label": "5 · Bottom", "ask": "What is at stake if the players do nothing?"},
        ],
    },
]

# Traditional / Waite major names. Golden Dawn swaps 8/11; Thoth uses aliases.
_TRAD_MAJORS = [
    (0, "The Fool", "Air", "Open road, leap, unearned trust, the blank page."),
    (1, "The Magician", "Mercury", "Will made tool. Skill, focus, the table's working hand."),
    (2, "The High Priestess", "Moon", "Hidden law, withheld file, intuition behind the veil."),
    (3, "The Empress", "Venus", "Growth, body, abundance, the living world pressing in."),
    (4, "The Emperor", "Aries", "Structure, command, the badge, the wall that holds."),
    (5, "The Hierophant", "Taurus", "Orthodoxy, initiation, the book as authority."),
    (6, "The Lovers", "Gemini", "Choice, bond, a fork that cannot stay theoretical."),
    (7, "The Chariot", "Cancer", "Directed motion, armor, victory that still needs a hand on the reins."),
    (8, "Strength", "Leo", "Nerve, composure, the animal will tamed without cruelty."),
    (9, "The Hermit", "Virgo", "Solitude, lamp, a search that refuses the crowd."),
    (10, "Wheel of Fortune", "Jupiter", "Turn of luck, cycle, the case that will not sit still."),
    (11, "Justice", "Libra", "Measure, verdict, what is owed coming due."),
    (12, "The Hanged Man", "Water", "Pause, surrender, seeing the room upside down."),
    (13, "Death", "Scorpio", "Ending that is also a door. Strip what cannot continue."),
    (14, "Temperance", "Sagittarius", "Blend, pace, two currents that must share one vessel."),
    (15, "The Devil", "Capricorn", "Binding, appetite, the contract you keep signing."),
    (16, "The Tower", "Mars", "Sudden breach. The lie's architecture fails."),
    (17, "The Star", "Aquarius", "Hope after wreckage. A clean signal in the dark."),
    (18, "The Moon", "Pisces", "Fog, dream, fear, the path that is not yet proven."),
    (19, "The Sun", "Sun", "Clarity, vitality, the thing finally named in daylight."),
    (20, "Judgement", "Fire", "Wake-up call, reckoning, the voice that summons the dead file."),
    (21, "The World", "Saturn", "Completion, threshold, the whole pattern visible at once."),
]

_THOTH_MAJOR_NAMES = {
    1: "The Magus",
    2: "The Priestess",
    8: "Adjustment",
    10: "Fortune",
    11: "Lust",
    14: "Art",
    20: "The Aeon",
    21: "The Universe",
}

_PIP_UP = {
    "Ace": "The suit's raw source — a seed, a first strike, a new current.",
    "2": "A pairing, a choice, a first balance or first clash.",
    "3": "The work becomes public: a third term, a plan, a crew.",
    "4": "A hold. Foundation, pause, or a box that keeps the suit contained.",
    "5": "Strain. Loss, argument, or the suit meeting its first real cost.",
    "6": "Passage. Help arrives, or the suit finds a road through.",
    "7": "Test. Cunning, patience, or a stand that is not yet won.",
    "8": "Motion or restriction — the suit either flows fast or binds tight.",
    "9": "Near-completion. The suit at almost-full strength, for good or ill.",
    "10": "The suit's harvest — overload, family, ruin, or finished form.",
}

_PIP_REV = {
    "Ace": "The seed is blocked, spilled, or not yet claimed.",
    "2": "The pairing stalls; the choice is ducked or forced.",
    "3": "The plan leaks; the third term is missing or hostile.",
    "4": "The box cracks, or the pause becomes a trap.",
    "5": "The wound festers, or pride refuses the loss.",
    "6": "Help is late, crooked, or a road that leads back.",
    "7": "The stand is bluff, delay, or a test failed in private.",
    "8": "Motion without aim, or a bind that pretends to be rest.",
    "9": "Almost is not enough; leftover fear or leftover hunger.",
    "10": "The harvest is too much, empty, or belonging to someone else.",
}

_COURT_ROLE = {
    "Page": "Messenger, student, first spark of the suit.",
    "Knight": "The suit in motion — pursuit, errand, attack.",
    "King": "The suit as command — mature authority, the last word.",
    "Queen": "The suit as inner mastery — reception, craft, atmosphere.",
    "Prince": "The suit as mind in action — analysis, vehicle, campaign.",
    "Princess": "The suit as earth of itself — embodiment, beginning, local fact.",
}

_SUIT_ELEMENT = {
    "Wands": "Fire",
    "Cups": "Water",
    "Swords": "Air",
    "Pentacles": "Earth",
    "Disks": "Earth",
}

_SUIT_THEME = {
    "Wands": "will, heat, work, enterprise",
    "Cups": "feeling, bond, dream, loyalty",
    "Swords": "mind, conflict, cut, testimony",
    "Pentacles": "body, money, craft, the material file",
    "Disks": "body, money, craft, the material file",
}


def _rev_major(text: str) -> str:
    return "Ill-dignified / reversed: " + text.rstrip(".") + " — blocked, excessive, or turned against the querent."


def _build_deck(deck_id: str) -> list[dict[str, Any]]:
    meta = DECK_META[deck_id]
    cards: list[dict[str, Any]] = []
    majors = list(_TRAD_MAJORS)
    if meta["justice_is_8"]:
        # Swap Strength (8) and Justice (11) numbering to GD/Thoth.
        by_n = {n: (n, name, corr, mean) for n, name, corr, mean in majors}
        s8, s11 = by_n[8], by_n[11]
        by_n[8] = (8, s11[1], s11[2], s11[3])
        by_n[11] = (11, s8[1], s8[2], s8[3])
        majors = [by_n[i] for i in range(22)]
    for num, name, corr, mean in majors:
        title = name
        if deck_id == "thoth":
            title = _THOTH_MAJOR_NAMES.get(num, name)
        cid = f"{deck_id}-major-{num:02d}"
        cards.append(
            {
                "id": cid,
                "deck": deck_id,
                "arcana": "major",
                "number": num,
                "numeral": str(num),
                "name": title,
                "suit": "",
                "element": corr if corr in ("Fire", "Water", "Air", "Earth") else "Spirit",
                "correspondence": corr,
                "upright": mean,
                "reversed": _rev_major(mean),
                "keywords": [w.strip() for w in mean.split(",")[:3]],
            }
        )
    ranks = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", *meta["courts"]]
    for suit in meta["suits"]:
        element = _SUIT_ELEMENT[suit]
        theme = _SUIT_THEME[suit]
        for rank in ranks:
            cid = f"{deck_id}-{suit.lower()}-{rank.lower()}"
            if rank in _COURT_ROLE:
                up = f"{rank} of {suit}: {_COURT_ROLE[rank]} Theme: {theme}."
                rev = f"Reversed {rank} of {suit}: the role misfires — immaturity, tyranny, or a mask of the suit."
            else:
                up = f"{rank} of {suit}: {_PIP_UP[rank]} Theme: {theme}."
                rev = f"Reversed {rank} of {suit}: {_PIP_REV[rank]}"
            cards.append(
                {
                    "id": cid,
                    "deck": deck_id,
                    "arcana": "minor",
                    "number": rank,
                    "numeral": rank,
                    "name": f"{rank} of {suit}",
                    "suit": suit,
                    "element": element,
                    "correspondence": f"{suit} · {element}",
                    "upright": up,
                    "reversed": rev,
                    "keywords": [suit.lower(), rank.lower(), element.lower()],
                }
            )
    return cards


_DECKS: dict[str, list[dict[str, Any]]] = {did: _build_deck(did) for did in DECK_IDS}
_BY_ID: dict[str, dict[str, Any]] = {c["id"]: c for cards in _DECKS.values() for c in cards}


def decks() -> list[dict[str, Any]]:
    out = []
    for did in DECK_IDS:
        meta = dict(DECK_META[did])
        meta["size"] = len(_DECKS[did])
        meta["major_count"] = 22
        meta["minor_count"] = len(_DECKS[did]) - 22
        out.append(meta)
    return out


def templates() -> list[dict[str, Any]]:
    """Reading templates (spreads), used by save grouping."""
    return [
        {"id": s["id"], "name": s["name"], "cards": [p["ask"] for p in s["positions"]]}
        for s in SPREADS
    ]


def public_payload() -> dict[str, Any]:
    return {
        "decks": decks(),
        "spreads": SPREADS,
        "templates": templates(),
        "cards_by_deck": {did: _DECKS[did] for did in DECK_IDS},
        "how_to_use": {
            "intro": (
                "Pick Golden Dawn, Thoth, or Traditional. Draw for the Active Game "
                "(Alien or Blade Runner). Saved readings feed Stories → Generate GM Prompt "
                "with the same TABLE VOICE mandate as every other ledger game."
            ),
            "ways": [
                {
                    "title": "GM influence",
                    "text": (
                        "The five-card spread is the default GM tool. Core / Left / Top / Right / Bottom "
                        "seed pressure, cause, faction, approach, and stakes. Stamp the reading into the "
                        "Alien or Blade Runner GM prompt. Gemini must not invent different cards, must not "
                        "puppet the player, and must ASK what you do next."
                    ),
                },
                {
                    "title": "Oracle",
                    "text": "One card names the force already in the room. Three cards are Root / Work / Crown.",
                },
                {
                    "title": "Keep the deck honest",
                    "text": (
                        "Thoth titles stay Thoth. Golden Dawn keeps Justice as VIII and Strength as XI. "
                        "Traditional keeps Strength as VIII and Justice as XI. Do not mix names across decks."
                    ),
                },
            ],
            "guidelines": [
                {
                    "title": "Same rules as the other games",
                    "text": "Players roll all dice. No unearned clues. One beat at a time. Address each PC by name. End with: What do you want to do next?",
                },
                {
                    "title": "The reading is fuel, not a script",
                    "text": "Weave every locked card into the session. Do not ignore a card. Do not ask the table to invent a plot you already have cards for.",
                },
            ],
            "during_play": [
                "If a card meaning is unclear, ASK — do not invent a different card.",
                "Elemental dignity (Golden Dawn / Thoth) modifies neighbors; it does not replace the card.",
                "Attach a named reading on Stories so the GM prompt carries the spread plus TABLE VOICE.",
            ],
        },
        "star_order": [
            {"slot": p["id"], "label": p["label"]} for p in SPREADS[2]["positions"]
        ],
    }


def card_by_id(card_id: str) -> dict[str, Any] | None:
    return _BY_ID.get(str(card_id or "").strip())


def spread_by_id(spread_id: str | None) -> dict[str, Any]:
    sid = (spread_id or "five").strip() or "five"
    for s in SPREADS:
        if s["id"] == sid:
            return s
    return SPREADS[2]


def draw(
    deck_id: str,
    spread_id: str = "five",
    *,
    rng: random.Random | None = None,
    question: str = "",
) -> dict[str, Any]:
    did = (deck_id or "").strip()
    if did not in _DECKS:
        raise ValueError("Choose Golden Dawn, Thoth, or Traditional.")
    spread = spread_by_id(spread_id)
    r = rng or random.Random()
    pool = list(_DECKS[did])
    r.shuffle(pool)
    n = spread["count"]
    picked = pool[:n]
    cards = []
    for i, card in enumerate(picked):
        reversed_ = r.random() < 0.5
        pos = spread["positions"][i]
        face = card["reversed"] if reversed_ else card["upright"]
        cards.append(
            {
                "id": card["id"],
                "name": card["name"],
                "label": card["name"],
                "deck": did,
                "arcana": card["arcana"],
                "suit": card["suit"],
                "element": card["element"],
                "correspondence": card["correspondence"],
                "position": i + 1,
                "slot": pos["id"],
                "slot_label": pos["label"],
                "ask": pos["ask"],
                "reversed": reversed_,
                "orientation": "Reversed" if reversed_ else "Upright",
                "summary": face,
                "principle": card["correspondence"],
            }
        )
    meta = DECK_META[did]
    log = build_log_text(deck=meta, spread=spread, question=question, cards=cards)
    return {
        "deck_id": did,
        "deck_name": meta["name"],
        "spread_id": spread["id"],
        "spread_name": spread["name"],
        "question": (question or "").strip(),
        "cards": cards,
        "log_text": log,
        "element_rule": meta["element_rule"],
    }


def build_log_text(
    *,
    deck: dict[str, Any],
    spread: dict[str, Any],
    question: str,
    cards: list[dict[str, Any]],
) -> str:
    lines = [
        f"Deck: {deck.get('name')}",
        f"Spread: {spread.get('name')}",
    ]
    q = (question or "").strip()
    if q:
        lines.append(f"Question: {q}")
    lines.append("")
    for card in cards:
        ori = "reversed" if card.get("reversed") else "upright"
        lines.append(f"{card.get('slot_label')} — {card.get('ask')}")
        lines.append(f"  → {card.get('name')} ({ori})")
        if card.get("principle"):
            lines.append(f"  Correspondence: {card.get('principle')}")
        if card.get("summary"):
            lines.append(f"  {card.get('summary')}")
        lines.append("")
    lines.append("Look at the cards together as pages of one story. Write the reading down, then weave it into the game.")
    lines.append(f"Elemental dignity: {deck.get('element_rule')}")
    return "\n".join(lines)


def format_reading_for_prompt(row: dict[str, Any], game: str | None = None) -> str:
    name = row.get("name") or "Untitled reading"
    template_name = row.get("template_name") or row.get("template_id") or ""
    question = (row.get("question") or "").strip()
    cards_raw = row.get("cards") if isinstance(row.get("cards"), list) else row.get("cards_json")
    if isinstance(cards_raw, str):
        try:
            cards_raw = json.loads(cards_raw)
        except Exception:
            cards_raw = []
    cards = list(cards_raw or [])
    gname = (game or "this game").strip() or "this game"
    lines = [
        "=== TAROT GM INFLUENCE ===",
        f"Named reading: {name}",
        f"Deck / spread: {template_name}",
    ]
    if question:
        lines.append(f"Question focused into the shuffle: {question}")
    lines.append("")
    lines.append(
        f"GM: Treat this reading as seeded story fuel for {gname}. "
        "Interpret against the spread questions. Do not invent different cards. "
        "ASK if a card meaning is unclear. Weave every card into the session. "
        "Do not puppet player characters. Players roll all dice."
    )
    lines.append("")
    for i, card in enumerate(cards):
        if not isinstance(card, dict):
            continue
        pos = card.get("slot_label") or card.get("label") or f"Card {i + 1}"
        ask = card.get("ask") or ""
        ori = "reversed" if card.get("reversed") else "upright"
        lines.append(f"  {pos} — {ask}")
        lines.append(f"     Card: {card.get('name') or card.get('label') or '?'} ({ori})")
        if card.get("principle") or card.get("correspondence"):
            lines.append(f"     Correspondence: {card.get('principle') or card.get('correspondence')}")
        if card.get("summary"):
            lines.append(f"     Meaning: {card['summary']}")
    log = (row.get("log_text") or "").strip()
    if log:
        lines.extend(["", "Reading notes (as written at the table):", log])
    lines.append("=== END TAROT GM INFLUENCE ===")
    return "\n".join(lines)


def inject_into_story(built: dict[str, Any], row: dict[str, Any] | None) -> dict[str, Any]:
    if not isinstance(built, dict) or not row:
        return built
    block = format_reading_for_prompt(row, game=built.get("game"))
    marker = "=== TAROT GM INFLUENCE ==="

    def _stamp(txt: str) -> str:
        if marker in txt:
            return txt
        voice = "=== TABLE VOICE (EVERY GAME) ==="
        if voice in txt:
            return txt.replace(voice, block + "\n\n" + voice, 1)
        return txt.rstrip() + "\n\n" + block + "\n"

    stamped = False
    for key in ("text", "gm_prompt", "prompt", "body"):
        val = built.get(key)
        if isinstance(val, str) and val.strip():
            built[key] = _stamp(val)
            stamped = True
    if not stamped:
        built["text"] = block + "\n"
    built["tarot_reading"] = {"id": row.get("id"), "name": row.get("name")}
    return built


def gm_prompt_pack(
    *,
    draw_payload: dict[str, Any],
    game: str | None = None,
    name: str = "",
) -> dict[str, Any]:
    gname = (game or "").strip() or "this game"
    did = (draw_payload.get("deck_id") or "").strip()
    sid = (draw_payload.get("spread_id") or "").strip() or "five"
    meta = DECK_META.get(did) or {}
    spread = spread_by_id(sid)
    deck_name = draw_payload.get("deck_name") or meta.get("name") or did or "Tarot"
    spread_name = draw_payload.get("spread_name") or spread.get("name") or sid
    row = {
        "name": name or f"{deck_name} {spread_name}",
        "template_name": f"{deck_name} — {spread_name}",
        "template_id": f"{did}:{spread.get('id') or sid}",
        "question": draw_payload.get("question") or "",
        "cards": draw_payload.get("cards") or [],
        "log_text": draw_payload.get("log_text") or "",
    }
    text = format_reading_for_prompt(row, game=gname)
    pack = {
        "game": gname if gname != "this game" else "Tarot",
        "title": row["name"],
        "text": text,
        "gm_prompt": text,
    }
    stamp_prompt(pack)
    return pack


def _row_from_sql(r: Any) -> dict[str, Any]:
    d = dict(r)
    raw = d.get("cards_json") or "[]"
    try:
        cards = json.loads(raw) if isinstance(raw, str) else (raw or [])
    except Exception:
        cards = []
    d["cards"] = cards
    return d


def list_saved_readings(
    conn: Any,
    *,
    owner_id: Optional[int] = None,
    table_id: Optional[int] = None,
) -> list[dict[str, Any]]:
    if conn is None:
        return []
    clauses: list[str] = []
    args: list[Any] = []
    if owner_id is not None and table_id is not None:
        clauses.append("(owner_id = ? OR table_id = ?)")
        args.extend([owner_id, table_id])
    elif owner_id is not None:
        clauses.append("owner_id = ?")
        args.append(owner_id)
    elif table_id is not None:
        clauses.append("table_id = ?")
        args.append(table_id)
    else:
        return []
    where = " AND ".join(clauses)
    rows = conn.execute(
        f"""
        SELECT id, name, template_id, template_name, question, cards_json, log_text,
               owner_id, table_id, created_at
        FROM tarot_readings
        WHERE {where}
        ORDER BY id DESC
        """,
        args,
    ).fetchall()
    return [_row_from_sql(r) for r in rows]


def readings_grouped_by_template(saved: list[dict[str, Any]]) -> list[dict[str, Any]]:
    groups: dict[str, dict[str, Any]] = {}
    order: list[str] = []
    for row in saved:
        tid = str(row.get("template_id") or "other")
        if tid not in groups:
            groups[tid] = {
                "id": tid,
                "name": row.get("template_name") or tid,
                "readings": [],
            }
            order.append(tid)
        groups[tid]["readings"].append(row)
    # Always show the three decks even when empty.
    for did in DECK_IDS:
        label = DECK_META[did]["name"]
        if not any(g["id"].startswith(did) for g in groups.values()):
            key = f"{did}:empty"
            groups[key] = {"id": key, "name": label, "readings": []}
            order.append(key)
    return [groups[k] for k in order]


def get_saved_reading(conn: Any, reading_id: Any) -> dict[str, Any] | None:
    if conn is None or reading_id in (None, "", "__NONE__", "None"):
        return None
    try:
        rid = int(reading_id)
    except (TypeError, ValueError):
        return None
    row = conn.execute(
        """
        SELECT id, name, template_id, template_name, question, cards_json, log_text,
               owner_id, table_id, created_at
        FROM tarot_readings WHERE id = ?
        """,
        (rid,),
    ).fetchone()
    return _row_from_sql(row) if row else None


def save_reading(
    conn: Any,
    *,
    name: str,
    template_id: str,
    question: str = "",
    card_ids: list[Any] | None = None,
    cards: list[Any] | None = None,
    log_text: str = "",
    owner_id: Optional[int] = None,
    table_id: Optional[int] = None,
    created_at: str = "",
    deck_id: str = "",
    spread_id: str = "",
) -> dict[str, Any]:
    title = (name or "").strip()
    if not title:
        raise ValueError("Name the reading before saving.")
    payload_cards: list[dict[str, Any]] = []
    if cards:
        for item in cards:
            if isinstance(item, dict) and item.get("id"):
                payload_cards.append(item)
    elif card_ids:
        for i, raw in enumerate(card_ids):
            cid = str(raw.get("id") if isinstance(raw, dict) else raw).strip()
            card = card_by_id(cid) or {"id": cid, "name": cid}
            payload_cards.append({"id": cid, "name": card.get("name"), "position": i + 1})
    if not payload_cards:
        raise ValueError("Draw cards first.")
    did = (deck_id or "").strip()
    sid = (spread_id or "").strip()
    tid = (template_id or "").strip()
    if ":" in tid and not did:
        did, _, sid = tid.partition(":")
    if not did:
        did = str(payload_cards[0].get("deck") or "traditional")
    if not sid:
        sid = {1: "one", 3: "three"}.get(len(payload_cards), "five")
    meta = DECK_META.get(did) or DECK_META["traditional"]
    spread = spread_by_id(sid)
    tid = f"{did}:{spread['id']}"
    tname = f"{meta['name']} — {spread['name']}"
    cur = conn.execute(
        """
        INSERT INTO tarot_readings
            (name, template_id, template_name, question, cards_json, log_text, owner_id, table_id, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            title,
            tid,
            tname,
            (question or "").strip(),
            json.dumps(payload_cards, ensure_ascii=False),
            (log_text or "").strip(),
            owner_id,
            table_id,
            created_at,
        ),
    )
    conn.commit()
    rid = cur.lastrowid
    return get_saved_reading(conn, rid) or {}

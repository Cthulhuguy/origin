import hashlib
import hmac
import json
import os
import random
import re
import secrets
import sqlite3
import time
from datetime import datetime, timedelta
from functools import wraps
from pathlib import Path
from urllib.parse import urlparse

from flask import (
    Flask,
    abort,
    flash,
    g,
    jsonify,
    redirect,
    render_template,
    request,
    send_from_directory,
    session,
    url_for,
)
from jinja2 import BaseLoader, ChoiceLoader, FileSystemLoader, TemplateNotFound
from werkzeug.exceptions import HTTPException
from werkzeug.security import check_password_hash, generate_password_hash
from werkzeug.utils import secure_filename

from generators.alien import CAREERS as ALIEN_CAREERS
from generators.alien import form_catalog as alien_form_catalog
from generators.alien import generate as generate_alien
from generators import alien_story
from generators import chargen_roll_instructions
from generators import chargen_ability_panels
from generators.alien_story import generate_alien_story
from generators import yokai_story
from generators.yokai_story import generate_yokai_story
from generators.blade_runner import ARCHETYPES as BR_ARCHETYPES
from generators.blade_runner import YEARS as BR_YEARS
from generators.blade_runner import generate as generate_blade_runner
from generators.blade_runner import public_lists as blade_runner_public_lists
from generators.blade_runner import REL_WHO as BR_REL_WHO
from generators.blade_runner import REL_LIKE as BR_REL_LIKE
from generators.blade_runner import REL_NOW as BR_REL_NOW
from generators.blade_runner import REL_NAMES as BR_REL_NAMES
from generators.blade_runner_rebels import REL_WHO as BR_REBEL_REL_WHO
from generators.blade_runner_rebels import REL_LIKE as BR_REBEL_REL_LIKE
from generators.blade_runner_rebels import REL_NOW as BR_REBEL_REL_NOW
from generators.blade_runner_rebels import REL_NAMES as BR_REBEL_REL_NAMES
from generators.blade_runner_rebels import REL_KNOWS as BR_REBEL_REL_KNOWS
from generators.blade_runner_rebels import REBEL_ARCHETYPES as BR_REBEL_ARCHETYPES
from generators.blade_runner_rebels import ORIGINS as BR_REBEL_ORIGINS
from generators.blade_runner_rebels import generate_rebel as generate_blade_runner_rebel
from generators.blade_runner_rebels import public_lists as blade_runner_rebel_public_lists
from generators.call_of_cthulhu import AGE_BANDS as COC_AGES
from generators.call_of_cthulhu import OCCUPATIONS as COC_OCCUPATIONS
from generators.call_of_cthulhu import generate as generate_coc
from generators.call_of_cthulhu import public_lists as call_of_cthulhu_public_lists
from generators import equipment_shop
from generators.delta_green import BONUS_PACKAGES as DG_BONUSES
from generators.delta_green import PROFESSIONS as DG_PROFESSIONS
from generators.delta_green import generate as generate_delta_green
from generators.delta_green import public_lists as delta_green_public_lists
from generators.dragonbane import KIN as DB_KIN
from generators.dragonbane import MAGIC_CLASSES as DB_MAGIC_CLASSES
from generators.dragonbane import PROFESSIONS as DB_PROFESSIONS
from generators.dragonbane import SCHOOLS as DB_SCHOOLS
from generators.dragonbane import generate as generate_dragonbane
from generators.dragonbane import public_lists as dragonbane_public_lists
from generators.yokai import SPECIES as YOKAI_SPECIES
from generators.yokai import form_catalog as yokai_form_catalog
from generators.yokai import generate as generate_yokai
from generators.kult import ADVANTAGES as KULT_ADVANTAGES
from generators.kult import ARCHETYPES as KULT_ARCHETYPES
from generators.kult import DARK_SECRETS as KULT_DARK_SECRETS
from generators.kult import DISADVANTAGES as KULT_DISADVANTAGES
from generators.kult import INFLUENCES as KULT_INFLUENCES
from generators.kult import attribute_focus as kult_attribute_focus
from generators.kult import generate as generate_kult
from generators.kult import suggested_attribute_scores as kult_suggested_attribute_scores
from generators import walking_dead_la_horrors
from generators import dragonbane_la_threats
from generators import la_folklore_creatures
from generators import mork_borg_la_beasts
from generators import mork_borg_la_beings
from generators import kult_la_threats
from generators import kult_story
from generators import kult_tarot
from generators import cursor_identity
from generators.kult_story import generate_kult_story
from generators.miami86_story import TABLES as MIAMI86_STORY_TABLES
from generators.miami86_story import generate as generate_miami86_story
from generators.miami86_story import rules_prompt as miami86_rules_prompt
from generators.miami86_story import travel_public_lists as miami86_travel_lists
from generators.marvel_story import generate as generate_marvel_story
from generators.marvel_story import public_lists as marvel_story_lists
from generators import marvel_secret_wars
from generators.delta_green_story import eaters_prompt as delta_green_eaters_prompt
from generators import delta_green_story
from generators.delta_green_story import generate_delta_green_briefing
from generators import delta_green_beasts
from generators import delta_green_latin_supernatural
from generators import delta_green_entities
from generators import mythos_catalog
from generators import call_of_cthulhu_story
from generators.call_of_cthulhu_story import generate_coc_briefing
from generators.marvel_generic_rules import generic_rules_prompt as marvel_generic_rules_prompt
from generators.gotham_rules import gotham_rules_prompt
from generators import gotham_story
from generators.gotham_story import generate_gotham_story
from generators import blade_runner_story
from generators.blade_runner_story import generate_blade_runner_story
# islands_of_weirdhope_story imported with character generator below
from generators import dragonbane_story
from generators.dragonbane_story import generate_dragonbane_story
from generators import arkand_story
from generators.arkand_story import generate_arkand_story
from generators.twilight_sword import KINS as TS_KINS
from generators.twilight_sword import ORIGINS as TS_ORIGINS
from generators.twilight_sword import WAYS as TS_WAYS
from generators.twilight_sword import generate as generate_twilight_sword
from generators.twilight_sword import generate_npc as generate_twilight_sword_npc
from generators.twilight_sword import public_lists as twilight_sword_public_lists
from generators.psycho_killa import generate as generate_psycho_killa
from generators.psycho_killa import public_lists as psycho_killa_public_lists
from generators import psycho_killa_story
from generators.psycho_killa_story import generate_character_gm_prompt as generate_psycho_killa_gm
from generators.psycho_killa_story import generate_psycho_killa_story
from generators.cthulhu_dreamt import generate as generate_cthulhu_dreamt
from generators.cthulhu_dreamt import public_lists as cthulhu_dreamt_public_lists
from generators.cthulhu_dreamt import form_catalog as cthulhu_dreamt_form_catalog
from generators.cthulhu_dreamt import (
    apply_pool_action as cthulhu_dreamt_apply_pool_action,
    normalize_pool_economy as cthulhu_dreamt_normalize_pools,
    WOUND_SEVERITIES as CTHULHU_DREAMT_WOUNDS,
)
from generators import cthulhu_dreamt_story
from generators.cthulhu_dreamt_story import generate_cthulhu_dreamt_story
from generators import twilight_sword_story
from generators.twilight_sword_story import generate_twilight_sword_story
from generators import twilight_sword_beasts
from generators import twilight_sword_entities
from generators import twilight_sword_monsters
from generators import twilight_sword_npcs

from generators.gm_voice import stamp_prompt
from generators.societies import apply_society_to_story, public_catalog as societies_public_catalog
from generators.romance import apply_romance_to_story, public_catalog as romance_public_catalog
from generators.story_npcs import (
    apply_story_npcs_to_story,
    apply_story_rivals_to_story,
    public_catalog as story_npc_public_catalog,
)
from generators.gotham import DISADVANTAGES as GOTHAM_DISADS
from generators.gotham import ETHICS_LEANS as GOTHAM_ETHICS
from generators.gotham import LEVELS as GOTHAM_LEVELS
from generators.gotham import TRAITS as GOTHAM_TRAITS
from generators.gotham import generate as generate_gotham
from generators.gotham import form_catalog as gotham_form_catalog
from generators.gotham import profile_index as gotham_profile_index
from generators.marvel import EXTRA_TRAITS as MARVEL_EXTRA_TRAITS
from generators.marvel import OCCUPATIONS as MARVEL_OCCUPATIONS
from generators.marvel import ORIGINS as MARVEL_ORIGINS
from generators.marvel import POWER_SETS as MARVEL_POWER_SETS
from generators.marvel import generate as generate_marvel
from generators import marvel_premade
from generators import gotham_premade
from generators.rotld import BACKGROUNDS as ROTLD_BACKGROUNDS
from generators.rotld import CLASSES as ROTLD_CLASSES
from generators.rotld import PROFESSIONS as ROTLD_PROFESSIONS
from generators.rotld import backgrounds_by_origin as rotld_backgrounds_by_origin
from generators.rotld import classes_by_origin as rotld_classes_by_origin
from generators.rotld import generate as generate_rotld
from generators import rotld_story
from generators.rotld_story import generate as generate_rotld_story
from generators.rotld_story import public_lists as rotld_story_lists
from generators.miami86 import generate as generate_miami86
from generators.miami86 import background_names as miami86_background_names
from generators.miami86 import gun_names as miami86_gun_names
from generators.miami86 import melee_names as miami86_melee_names
from generators.miami86 import armor_names as miami86_armor_names
from generators.miami86 import vehicle_names as miami86_vehicle_names
from generators.miami86 import form_catalog as miami86_form_catalog
from generators.miami86 import NAME_STYLES as MIAMI86_NAME_STYLES
from generators.miami86 import TRAITS as MIAMI86_TRAITS
from generators.islands_of_weirdhope import generate as generate_weirdhope
from generators.islands_of_weirdhope import public_lists as weirdhope_public_lists
from generators.islands_of_weirdhope import form_catalog as weirdhope_form_catalog
from generators import islands_of_weirdhope_story
from generators.islands_of_weirdhope_story import generate_islands_of_weirdhope_story
from generators import eco_mofos
from generators.eco_mofos import generate as generate_eco_mofos
from generators.eco_mofos import public_lists as eco_mofos_public_lists
from generators.eco_mofos import form_catalog as eco_mofos_form_catalog
from generators import eco_mofos_story
from generators.eco_mofos_story import generate_eco_mofos_story
from generators import mothership
from generators.mothership import generate as generate_mothership
from generators.mothership import form_catalog as mothership_form_catalog
from generators import mothership_story
from generators.mothership_story import generate_mothership_story
from generators import mothership_ships
from generators import mothership_rolls
from generators.pregen_portraits import static_filename_for_portrait
from generators.vaesen import ARCHETYPES as VAESEN_ARCHETYPES
from generators.vaesen import generate as generate_vaesen
from generators.vaesen import form_catalog as vaesen_form_catalog
from generators.vaesen import public_lists as vaesen_public_lists
from generators.walking_dead import ARCHETYPES as TWD_ARCHETYPES
from generators.walking_dead import HAVENS as TWD_HAVENS
from generators.walking_dead import generate as generate_walking_dead
from generators.walking_dead import form_catalog as walking_dead_form_catalog
from generators.walking_dead import public_lists as walking_dead_public_lists
from generators.walking_dead_story import generate as generate_walking_dead_story
from generators.walking_dead_story import public_lists as walking_dead_story_lists
from generators.roster_prompt import (
    as_sheet,
    miami86_roster_block,
    pirate_borg_roster_block,
    walking_dead_roster_block,
)
from generators.vaesen_lifepath import generate as generate_vaesen_lifepath
from generators.vaesen_lifepath import form_catalog as vaesen_lifepath_form_catalog
from generators.vaesen_lifepath import public_lists as vaesen_lifepath_public_lists
from generators import vaesen_story
from generators.vaesen_story import generate_vaesen_story
from generators import vaesen_pregen_stories
from generators.vaesen_pregen_stories import generate_vaesen_pregen_story
from generators.world_countries import public_lists as world_countries_public_lists
from generators.mental_conditions import public_lists as mental_conditions_public_lists
from generators import mental_conditions
from generators.background_tables import public_lists as background_tables_public_lists
from generators import background_tables

ROOT = Path(__file__).resolve().parent
DATA_DIR = Path(os.environ.get("TABLE_LEDGER_DATA") or (ROOT / "data"))
DB_PATH = DATA_DIR / "table_ledger.db"
UPLOAD_DIR = Path(os.environ.get("TABLE_LEDGER_UPLOADS") or (DATA_DIR / "uploads"))
ALLOWED_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp"}
PORTRAIT_EXT = {".png", ".jpg", ".jpeg"}
_storage_ready = False

app = Flask(
    __name__,
    template_folder=str(ROOT / "templates"),
    static_folder=str(ROOT / "static"),
)


class _BundledTemplateLoader(BaseLoader):
    """Jinja loader that reads templates baked into generators.bundled_templates.

    Grok Build runs the function without guaranteeing templates/ on disk.
    """

    def get_source(self, environment, template):
        try:
            from generators.bundled_templates import TEMPLATES
        except Exception as err:
            raise TemplateNotFound(template) from err
        src = TEMPLATES.get(template)
        if src is None:
            raise TemplateNotFound(template)
        return src, template, lambda: True


_disk_templates = ROOT / "templates"
if _disk_templates.is_dir():
    app.jinja_loader = ChoiceLoader(
        [FileSystemLoader(str(_disk_templates)), _BundledTemplateLoader()]
    )
else:
    app.jinja_loader = _BundledTemplateLoader()

_host_static_ready = False


def _ensure_host_static() -> None:
    """Unpack bundled CSS/JS/fonts to /tmp when static/ is not on the host disk."""
    global _host_static_ready
    if _host_static_ready:
        return
    disk = ROOT / "static" / "css" / "fonts.css"
    if disk.is_file():
        _host_static_ready = True
        return
    dest = Path("/tmp/blade-alien-static")
    try:
        from generators.bundled_static import STATIC

        dest.mkdir(parents=True, exist_ok=True)
        for rel, data in STATIC.items():
            path = dest / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            if not path.is_file():
                path.write_bytes(data)
        app.static_folder = str(dest)
    except Exception as err:
        print("static extract failed:", err, flush=True)
    _host_static_ready = True


app.config["MAX_CONTENT_LENGTH"] = 64 * 1024 * 1024
# Stay signed in across browser restarts (sliding refresh on each visit).
app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(days=180)
app.config["SESSION_REFRESH_EACH_REQUEST"] = True
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_NAME"] = os.environ.get("SESSION_COOKIE_NAME") or "blade_alien_session"
def _want_secure_cookies() -> bool:
    """HTTPS hosts need Secure cookies; plain local http://127.0.0.1 must stay off."""
    raw = (os.environ.get("SESSION_COOKIE_SECURE") or "").strip().lower()
    if raw in ("0", "false", "no", "off"):
        return False
    if raw in ("1", "true", "yes", "on"):
        return True
    # Auto-on for known hosted / reverse-proxy environments.
    for key in (
        "FLY_APP_NAME",
        "CURSOR_APP_URL",
        "WEBSITE_HOSTNAME",
        "RENDER_EXTERNAL_URL",
        "RAILWAY_PUBLIC_DOMAIN",
        "CURSOR_APPS_DOMAIN",
        "CURSOR_APP_ID",
        "VERCEL",
    ):
        if (os.environ.get(key) or "").strip():
            return True
    return False


app.config["SESSION_COOKIE_SECURE"] = _want_secure_cookies()
# On hosted HTTPS proxies, prefer https URLs; leave unset for local http://127.0.0.1.
_scheme = (os.environ.get("PREFERRED_URL_SCHEME") or "").strip()
if _scheme:
    app.config["PREFERRED_URL_SCHEME"] = _scheme
elif app.config["SESSION_COOKIE_SECURE"]:
    app.config["PREFERRED_URL_SCHEME"] = "https"

# Trust X-Forwarded-* from the publish / Fly proxy so URL + Secure cookies match HTTPS.
try:
    from werkzeug.middleware.proxy_fix import ProxyFix

    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_prefix=1)
except Exception:
    pass

CSRF_COOKIE_NAME = "csrf_token"


def _csrf_hmac(user_id: int) -> str:
    """Deterministic CSRF for a signed-in user (does not depend on session['_csrf'] surviving)."""
    raw = app.secret_key
    key = raw.encode("utf-8") if isinstance(raw, str) else bytes(raw)
    return hmac.new(key, f"csrf:v1:{int(user_id)}".encode("utf-8"), hashlib.sha256).hexdigest()


def _csrf_identity_token(sub: str) -> str:
    """CSRF that stays valid even if SQLite assigns a new users.id after a wipe."""
    raw = app.secret_key
    key = raw.encode("utf-8") if isinstance(raw, str) else bytes(raw)
    return hmac.new(key, f"csrf:ident:v1:{sub}".encode("utf-8"), hashlib.sha256).hexdigest()


def _request_identity():
    try:
        return cursor_identity.read_identity(request.headers)
    except Exception:
        return None


def _secret_key() -> str:
    """Stable signing key so login cookies survive restarts and Fly deploys.

    Prefer SECRET_KEY env. Never require a disk write: serverless hosts are
    read-only except /tmp, and Grok Build opens / before any secret is set.
    """
    env = (os.environ.get("SECRET_KEY") or "").strip()
    if env:
        return env
    candidates = [
        DATA_DIR / "secret_key.txt",
        ROOT / "data" / "secret_key.txt",
        Path("/tmp/blade_alien_secret_key.txt"),
    ]
    for path in candidates:
        try:
            if path.is_file():
                key = path.read_text(encoding="utf-8").strip()
                if key:
                    return key
        except OSError:
            continue
    app_id = (os.environ.get("CURSOR_APP_ID") or "").strip()
    if app_id:
        # Same key on every instance so session cookies survive cold starts
        # even when SECRET_KEY is not in the environment.
        return hmac.new(b"blade-alien-session-v1", app_id.encode("utf-8"), hashlib.sha256).hexdigest()
    key = secrets.token_hex(32)
    for path in (
        Path("/tmp/blade_alien_secret_key.txt"),
        DATA_DIR / "secret_key.txt",
        ROOT / "data" / "secret_key.txt",
    ):
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(key, encoding="utf-8")
            break
        except OSError:
            continue
    return key


app.secret_key = _secret_key()


def _establish_login(
    user_id: int,
    *,
    remember: bool = True,
    username: str = "",
    display_name: str = "",
) -> None:
    """Sign the browser in. Remember=True keeps the cookie for PERMANENT_SESSION_LIFETIME."""
    session.clear()
    session["user_id"] = int(user_id)
    session.permanent = bool(remember)
    if username:
        session["username"] = str(username)
    if display_name:
        session["display_name"] = str(display_name)
    # HMAC tied to user_id — stable even when proxies drop later session writes.
    tok = _csrf_hmac(int(user_id))
    session["_csrf"] = tok
    g._csrf_token = tok


@app.template_global()
def portrait_static(portrait):
    """Flask static filename for a character portrait (uploads/ or portraits/)."""
    return static_filename_for_portrait(portrait)


@app.template_global()
def portrait_url(portrait):
    """URL for a portrait: packaged art stays public; user uploads need a session."""
    ps = static_filename_for_portrait(portrait)
    if not ps:
        return ""
    if ps.startswith("portraits/"):
        return url_for("static", filename=ps)
    name = ps.split("/")[-1]
    return url_for("serve_user_file", filename=name)


@app.template_global()
def user_file_url(filename):
    """Auth-gated URL for a file stored in the upload directory."""
    name = (filename or "").strip().lstrip("/")
    if not name or "/" in name or "\\" in name or name in (".", ".."):
        return ""
    if name.startswith("uploads/"):
        name = name[len("uploads/") :]
    return url_for("serve_user_file", filename=name)


@app.template_global()
def csrf_token():
    """CSRF secret: HMAC(user_id) when signed in, else a session/cookie random token."""
    ident = _request_identity()
    sub = (ident or {}).get("sub") if ident else ""
    if sub:
        tok = _csrf_identity_token(str(sub))
        session["_csrf"] = tok
        g._csrf_token = tok
        return tok
    uid = session.get("user_id")
    if uid:
        tok = _csrf_hmac(int(uid))
        session["_csrf"] = tok
        g._csrf_token = tok
        return tok
    tok = (session.get("_csrf") or "").strip()
    if not tok:
        cookie_tok = (request.cookies.get(CSRF_COOKIE_NAME) or "").strip()
        tok = cookie_tok if len(cookie_tok) >= 32 else secrets.token_hex(32)
        session["_csrf"] = tok
    g._csrf_token = tok
    return tok


def _csrf_cookie_secure() -> bool:
    if app.config.get("SESSION_COOKIE_SECURE"):
        return True
    try:
        return request.is_secure or (
            (request.headers.get("X-Forwarded-Proto") or "").split(",")[0].strip().lower()
            == "https"
        )
    except Exception:
        return False


def _set_csrf_cookie(response, tok: str):
    if not tok:
        return response
    # Not HttpOnly so the page can re-inject the token if a hidden field is stripped.
    response.set_cookie(
        CSRF_COOKIE_NAME,
        tok,
        max_age=int(app.config["PERMANENT_SESSION_LIFETIME"].total_seconds()),
        httponly=False,
        samesite="Lax",
        secure=_csrf_cookie_secure(),
        path="/",
    )
    return response


def _csrf_tokens_match(provided: str, expected: str) -> bool:
    if not provided or not expected:
        return False
    if len(provided) != len(expected):
        return False
    try:
        return secrets.compare_digest(provided, expected)
    except (TypeError, ValueError):
        return False


def _csrf_candidates_from_request() -> list[str]:
    """Explicit CSRF tokens sent in the form body, JSON body, or X-CSRF-Token header."""
    found: list[str] = []
    try:
        for val in request.form.getlist("_csrf"):
            v = (val or "").strip()
            if v and v not in found:
                found.append(v)
    except Exception:
        pass
    header = (request.headers.get("X-CSRF-Token") or "").strip()
    if header and header not in found:
        found.append(header)
    if request.is_json:
        try:
            body = request.get_json(silent=True)
            if isinstance(body, dict):
                jv = str(body.get("_csrf") or "").strip()
                if jv and jv not in found:
                    found.append(jv)
        except Exception:
            pass
    return found


def _safe_local_next(raw: str | None, fallback: str) -> str:
    """Only allow relative in-app paths for post-action redirects."""
    val = (raw or "").strip()
    if not val or not val.startswith("/") or val.startswith("//") or "\\" in val:
        return fallback
    parsed = urlparse(val)
    if parsed.scheme or parsed.netloc:
        return fallback
    return val


def _validate_csrf() -> bool:
    """Require an explicit CSRF token (form field, JSON field, or X-CSRF-Token header).

    Tokens match either the signed-in user's HMAC secret or the session's random
    CSRF secret. Never accept a cookie alone or an Origin/Referer wildcard.
    """
    candidates = _csrf_candidates_from_request()
    session_tok = (session.get("_csrf") or "").strip()
    uid = session.get("user_id")
    expected_hmac = _csrf_hmac(int(uid)) if uid else ""
    ident = _request_identity()
    ident_tok = _csrf_identity_token(str(ident["sub"])) if ident and ident.get("sub") else ""

    for provided in candidates:
        if ident_tok and _csrf_tokens_match(provided, ident_tok):
            session["_csrf"] = provided
            g._csrf_token = provided
            return True
        if expected_hmac and _csrf_tokens_match(provided, expected_hmac):
            session["_csrf"] = provided
            g._csrf_token = provided
            return True
        if session_tok and _csrf_tokens_match(provided, session_tok):
            return True

    return False


USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,24}$")
OPEN_ENDPOINTS = {
    "home",
    "login",
    "login_reset",
    "register",
    "tutorial",
    "static",
    "resolve_background",
    "health",
}
LIGHT_ENDPOINTS = frozenset(OPEN_ENDPOINTS | {"static"})


def _skip_heavy_catalogs() -> bool:
    """Home / login / character generate must skip Stories catalogs."""
    try:
        ep = request.endpoint or ""
        if ep in LIGHT_ENDPOINTS:
            return True
        if ep in ("characters", "character_sheet") or ep.startswith("generate_"):
            return True
        return False
    except Exception:
        return True


def _safe_ctx(factory, fallback):
    if _skip_heavy_catalogs():
        return fallback
    try:
        return factory()
    except Exception:
        return fallback
CSRF_EXEMPT_ENDPOINTS = {
    "static",
    "health",
    "resolve_background",
}
SAFE_URL_RE = re.compile(r"^https?://", re.I)

LEDGER_GAMES = [
    "Alien",
    "Blade Runner",
]

LEDGER_GAME_EXTRAS = []


# One Ledger entry for both WeirdHope (archipelago) and Eco-Mofos (wastes).
WEIRDHOPE_ECO_GAME = "Island of WeirdHope / Eco-Mofos"
GAME_NAME_ALIASES = {
    "islands of weirdhope": WEIRDHOPE_ECO_GAME,
    "island of weirdhope": WEIRDHOPE_ECO_GAME,
    "islands of weird hope": WEIRDHOPE_ECO_GAME,
    "island of weird hope": WEIRDHOPE_ECO_GAME,
    "islands of weirdhope / eco-mofos": WEIRDHOPE_ECO_GAME,
    "island of weirdhope / eco-mofos": WEIRDHOPE_ECO_GAME,
    "island of weirdhope/eco-mofos": WEIRDHOPE_ECO_GAME,
    "weirdhope": WEIRDHOPE_ECO_GAME,
    "eco-mofos": WEIRDHOPE_ECO_GAME,
    "eco mofos": WEIRDHOPE_ECO_GAME,
    "ecomofos": WEIRDHOPE_ECO_GAME,
    "eco-mofos!!": WEIRDHOPE_ECO_GAME,
    "cthulhu dreampt": "Cthulhu Dreamt",
    "cthulhu dreamt": "Cthulhu Dreamt",
    "cthulhudreamt": "Cthulhu Dreamt",
    "cthulhudreampt": "Cthulhu Dreamt",
    "gotham": "Gotham RPG",
    "gotham rpg": "Gotham RPG",
    "batman": "Gotham RPG",
    "marvel": "Marvel Multiverse RPG",
    "marvel multiverse": "Marvel Multiverse RPG",
    "marvel multiverse rpg": "Marvel Multiverse RPG",
    "living dead": "Return of the Living Dead",
    "return of the living dead": "Return of the Living Dead",
    "rotld": "Return of the Living Dead",
    "walking dead": "The Walking Dead",
    "the walking dead": "The Walking Dead",
    "twd": "The Walking Dead",
    "kult": "Kult: Divinity Lost",
    "divinity lost": "Kult: Divinity Lost",
    "kult: divinity lost": "Kult: Divinity Lost",
    "kult divinity lost": "Kult: Divinity Lost",
    "blade runner rpg": "Blade Runner",
    "bladerunner": "Blade Runner",
    "yokai": "Yōkai",
    "yōkai ttrpg": "Yōkai",
    "yokai ttrpg": "Yōkai",
    "psycho killa": "Psycho-Killa",
    "psychokilla": "Psycho-Killa",
    "miami86": "Miami 86",
}




@app.context_processor
def inject_games():
    seen = set()
    catalog = []
    for name in LEDGER_GAMES + LEDGER_GAME_EXTRAS:
        if name not in seen:
            catalog.append(name)
            seen.add(name)
    return {
        "ledger_games": LEDGER_GAMES,
        "ledger_game_catalog": catalog,
        "game_name_aliases": GAME_NAME_ALIASES,
        "weirdhope_eco_game": WEIRDHOPE_ECO_GAME,
    }


@app.context_processor
def inject_societies_catalog():
    """Shared Society / Group options for every Story Generator template."""
    return _safe_ctx(
        lambda: {"societies_catalog": societies_public_catalog()},
        {"societies_catalog": {}},
    )


@app.context_processor
def inject_romance_catalog():
    """Shared Romance (Ch. 23) options for every Story Generator template."""
    return _safe_ctx(
        lambda: {"romance_catalog": romance_public_catalog()},
        {"romance_catalog": {}},
    )


@app.context_processor
def inject_story_npc_catalog():
    """Per-game player class / archetype lists for Stories NPC dropdowns."""
    def _load():
        from generators import famous_pos_npcs, shared_npcs

        return {
            "story_npc_catalog": story_npc_public_catalog(),
            "shared_npcs_options": shared_npcs.catalog_options(),
            "real_life_npcs_lists": shared_npcs.public_lists(),
            "famous_pos_npcs_lists": famous_pos_npcs.public_lists(),
        }

    return _safe_ctx(
        _load,
        {
            "story_npc_catalog": {},
            "shared_npcs_options": [],
            "real_life_npcs_lists": {},
            "famous_pos_npcs_lists": {},
        },
    )


@app.context_processor
def inject_world_countries():
    """Shared Country of Origin / Mother & Father Ancestry lists for character generators."""
    return _safe_ctx(
        lambda: {"world_countries_lists": world_countries_public_lists()},
        {"world_countries_lists": {}},
    )


@app.context_processor
def inject_mental_conditions():
    """Shared Mental Condition catalog for CoC / Delta Green / Miami 86."""
    return _safe_ctx(
        lambda: {"mental_conditions_lists": mental_conditions_public_lists()},
        {"mental_conditions_lists": {}},
    )


@app.context_processor
def inject_background_tables():
    """Shared Character Creation background tables (Heinrich CoC Guide PDFs)."""
    return _safe_ctx(
        lambda: {"background_tables_lists": background_tables_public_lists()},
        {"background_tables_lists": {}},
    )


def origin_ancestry_kwargs():
    """Form fields shared by Vaesen / Miami 86 / CoC / Delta Green / Gotham / Marvel generators."""
    return {
        "country_of_origin": request.form.get("country_of_origin") or "",
        "mother_ancestry": request.form.get("mother_ancestry") or "",
        "father_ancestry": request.form.get("father_ancestry") or "",
    }


def mental_condition_kwargs():
    """Form field shared by CoC / Delta Green / Miami 86 generators."""
    return {"mental_condition": request.form.get("mental_condition") or ""}


def background_creation_kwargs():
    """Form fields for shared Character Creation background dropdowns."""
    return background_tables.form_kwargs_from_request(request.form.get)


def stamp_background_creation(built):
    """Persist resolved background-table picks onto sheet + notes."""
    return background_tables.stamp_built(built, background_creation_kwargs())


@app.context_processor
def inject_mork_borg_la_beasts():
    """Latin American Beasts catalog for Mörk Borg Story Generators."""
    return _safe_ctx(
        lambda: {"mork_borg_la_beasts_lists": mork_borg_la_beasts.public_lists()},
        {"mork_borg_la_beasts_lists": {}},
    )


@app.context_processor
def inject_mork_borg_la_beings():
    """Latin American Interdimensional Beings catalog for Mörk Borg Story Generators."""
    return _safe_ctx(
        lambda: {"mork_borg_la_beings_lists": mork_borg_la_beings.public_lists()},
        {"mork_borg_la_beings_lists": {}},
    )


@app.context_processor
def inject_kult_la_threats():
    """Latin American Threats catalog for Kult: Divinity Lost Story Generator."""
    return _safe_ctx(
        lambda: {"kult_la_threats_lists": kult_la_threats.public_lists()},
        {"kult_la_threats_lists": {}},
    )


@app.context_processor
def inject_miami86_travel():
    """Over State Lines + Over Seas catalogs for Miami 86 Stories."""
    return _safe_ctx(
        lambda: {"miami86_travel_lists": miami86_travel_lists()},
        {"miami86_travel_lists": {}},
    )


@app.context_processor
def inject_walking_dead_la_horrors():
    """Latin Horrors (Origins roster — La Llorona, Sombrerón, …) for Walking Dead Stories."""
    return _safe_ctx(
        lambda: {"walking_dead_la_horrors_lists": walking_dead_la_horrors.public_lists()},
        {"walking_dead_la_horrors_lists": {}},
    )


@app.context_processor
def inject_dragonbane_la_threats():
    """Latin American Folklore Creatures (Origins roster) for Dragonbane Stories."""
    return _safe_ctx(
        lambda: {"dragonbane_la_threats_lists": dragonbane_la_threats.public_lists()},
        {"dragonbane_la_threats_lists": {}},
    )


@app.context_processor
def inject_la_folklore_creatures():
    """Shared Latin American Folklore Creatures & Beasts for every Story Generator."""
    return _safe_ctx(
        lambda: {"la_folklore_creatures_lists": la_folklore_creatures.public_lists()},
        {"la_folklore_creatures_lists": {}},
    )


@app.context_processor
def inject_delta_green_beasts():
    """Latin American Beasts catalog for Delta Green Story Generator."""
    return _safe_ctx(
        lambda: {"delta_green_beasts_lists": delta_green_beasts.public_lists()},
        {"delta_green_beasts_lists": {}},
    )


@app.context_processor
def inject_delta_green_entities():
    """Latin American Entities catalog for Delta Green Story Generator."""
    return _safe_ctx(
        lambda: {"delta_green_entities_lists": delta_green_entities.public_lists()},
        {"delta_green_entities_lists": {}},
    )


@app.context_processor
def inject_delta_green_latin_supernatural():
    """Latin Supernatural catalog for Delta Green Story Generator."""
    return _safe_ctx(
        lambda: {"delta_green_latin_supernatural_lists": delta_green_latin_supernatural.public_lists()},
        {"delta_green_latin_supernatural_lists": {}},
    )


@app.context_processor
def inject_mythos_catalog():
    """Shared Mythos / cult / deity / beast / folklore / Yith catalogs for CoC & DG Stories."""
    return _safe_ctx(
        lambda: {"mythos_catalog_lists": mythos_catalog.public_lists()},
        {"mythos_catalog_lists": {}},
    )


@app.context_processor
def inject_twilight_sword_beasts():
    """Latin American Beasts catalog for Twilight Sword Story Generator."""
    return _safe_ctx(
        lambda: {"twilight_sword_beasts_lists": twilight_sword_beasts.public_lists()},
        {"twilight_sword_beasts_lists": {}},
    )


@app.context_processor
def inject_twilight_sword_entities():
    """Latin American Entities catalog for Twilight Sword Story Generator."""
    return _safe_ctx(
        lambda: {"twilight_sword_entities_lists": twilight_sword_entities.public_lists()},
        {"twilight_sword_entities_lists": {}},
    )






def _delta_green_beast_choices_from_form():
    return [
        request.form.get("beast_1"),
        request.form.get("beast_2"),
        request.form.get("beast_3"),
        request.form.get("beast_4"),
    ]


def _delta_green_entity_choices_from_form():
    return [
        request.form.get("entity_1"),
        request.form.get("entity_2"),
        request.form.get("entity_3"),
        request.form.get("entity_4"),
    ]


def _delta_green_supernatural_choices_from_form():
    return [
        request.form.get("supernatural_1"),
        request.form.get("supernatural_2"),
        request.form.get("supernatural_3"),
        request.form.get("supernatural_4"),
    ]


def _mythos_choices_from_form():
    """Mythos + setting geo + added lore for CoC / Delta Green Stories."""
    return mythos_catalog.choices_from_form(request.form.get)


def _twilight_sword_beast_choices_from_form():
    return [
        request.form.get("beast_1"),
        request.form.get("beast_2"),
        request.form.get("beast_3"),
        request.form.get("beast_4"),
    ]


def _twilight_sword_entity_choices_from_form():
    return [
        request.form.get("entity_1"),
        request.form.get("entity_2"),
        request.form.get("entity_3"),
        request.form.get("entity_4"),
    ]


def _twilight_sword_minion_choices_from_form():
    return [
        request.form.get("ts_minion_1"),
        request.form.get("ts_minion_2"),
        request.form.get("ts_minion_3"),
        request.form.get("ts_minion_4"),
        request.form.get("ts_minion_5"),
    ]


def _twilight_sword_boss_choices_from_form():
    return [
        request.form.get("ts_boss_1"),
        request.form.get("ts_boss_2"),
    ]


def _twilight_sword_npc_choices_from_form():
    return [
        request.form.get("ts_npc_1"),
        request.form.get("ts_npc_2"),
        request.form.get("ts_npc_3"),
        request.form.get("ts_npc_4"),
        request.form.get("ts_npc_5"),
    ]


def finalize_story(
    built: dict,
    society: str | None = None,
    game: str | None = None,
    conn=None,
    table_id=None,
) -> dict:
    """Inject society + romance + NPC seeds (if any), then stamp standing table voice.

    ``game`` may be passed explicitly for generators that omit ``built["game"]``
    until the JSON response (Dragonbane, Arkand, Frontier Scum). Society inject
    is fail-closed when the game is unknown or has no society catalog.
    Romance is shared across every Story Generator (None omits; Random resolves).
    Story NPCs (npc_class_1..3) load Pre-Generated class sheets and/or made
    Characters (``char:<id>``) into the GM prompt as TEAM COMPANIONS.
    Story Rivals (rival_1..3) stamp the same made Characters as antagonist
    competitors (not party companions).
    """
    from generators.story_npcs import row_matches_story_game

    game_name = game or built.get("game")
    if game_name and not built.get("game"):
        built["game"] = game_name
    apply_society_to_story(
        built,
        society if society is not None else request.form.get("society"),
        game=game_name,
    )
    apply_romance_to_story(built, form_get=request.form.get)
    close_conn = False
    if conn is None:
        try:
            conn = db()
            close_conn = True
        except Exception:
            conn = None
    try:
        saved_loader = None
        roster_randomizer = None
        if conn is not None:

            def saved_loader(cid: int):
                row = character_access_row(conn, cid)
                if not row:
                    return None
                # Only stamp same-game roster sheets into Party NPC / Rival slots.
                if not row_matches_story_game(row["game"] if hasattr(row, "keys") else getattr(row, "game", None), game_name):
                    return None
                return row

            def roster_randomizer():
                try:
                    rows = conn.execute(
                        "SELECT * FROM characters ORDER BY name COLLATE NOCASE"
                    ).fetchall()
                except Exception:
                    return None
                pool = []
                for row in rows or []:
                    g = row["game"] if hasattr(row, "keys") else getattr(row, "game", None)
                    if not row_matches_story_game(g, game_name):
                        continue
                    # Prefer characters the current user can access.
                    if character_access_row(conn, row["id"] if hasattr(row, "keys") else row[0]):
                        pool.append(row)
                return random.choice(pool) if pool else None

        # Player Characters first so Party NPCs / Rivals can sit with the cast
        # (especially before long Twilight Trials / Notebook adventure text).
        try:
            from generators.story_pcs import apply_story_pcs_to_story

            apply_story_pcs_to_story(
                built,
                form_get=request.form.get,
                game=game_name,
                conn=conn,
                access_row=character_access_row,
            )
        except Exception:
            pass
        apply_story_npcs_to_story(
            built,
            form_get=request.form.get,
            game=game_name,
            saved_loader=saved_loader,
        )
        # Rivals after Party NPCs so the stamp sits beside companions but stays antagonistic.
        apply_story_rivals_to_story(
            built,
            form_get=request.form.get,
            game=game_name,
            saved_loader=saved_loader,
            roster_randomizer=roster_randomizer,
        )
        # Real Life NPCs (real_npc_1..3) & Famous POS NPCs (pos_npc_1..3) across ALL games.
        try:
            from generators import shared_npcs

            shared_npcs.apply_real_life_npcs_to_story(
                built,
                form_get=request.form.get,
                game=game_name,
            )
        except Exception:
            pass
        try:
            from generators import famous_pos_npcs

            famous_pos_npcs.apply_famous_pos_npcs_to_story(
                built,
                form_get=request.form.get,
                game=game_name,
            )
        except Exception:
            pass
        # Shared Latin American Folklore Creatures & Beasts (la_creature_1..4, la_beast_1..4).
        try:
            la_folklore_creatures.apply_to_story(
                built,
                form_get=request.form.get,
                game=game_name,
            )
        except Exception:
            pass
        # Setting — Countries / US States / Colombian Cities (all games except
        # Twilight Sword, Dragonbane, Blade Runner, Alien). Mythos games that
        # already ran inject_into_briefing skip via marker detection.
        try:
            mythos_catalog.apply_setting_geo_to_story(
                built,
                form_get=request.form.get,
                game=game_name,
            )
        except Exception:
            pass
        # Equipment.pdf Shop Kit attachment (same exclusion list).
        try:
            from generators.equipment_shop import apply_equipment_shop_to_story

            apply_equipment_shop_to_story(
                built,
                form_get=request.form,
                getlist=request.form.getlist,
                game=game_name,
            )
        except Exception:
            pass
        # Explicit dump of every locked Stories dropdown / note so Gemini Copy
        # never loses a selection a generator forgot to expand into the briefing.
        try:
            from generators.story_selections import apply_story_selections_to_story

            apply_story_selections_to_story(
                built,
                form_get=request.form,
                getlist=request.form.getlist,
            )
        except Exception:
            pass
        # English / Spanish / both — one control for every Stories generator.
        try:
            from generators.prompt_language import apply_prompt_language_to_story

            apply_prompt_language_to_story(built, form_get=request.form)
        except Exception:
            pass
        # Named Tarot reading (Golden Dawn / Thoth / Traditional) as GM influence.
        try:
            if conn is not None:
                row = kult_tarot.get_saved_reading(
                    conn, request.form.get("tarot_reading_id")
                )
                kult_tarot.inject_into_story(built, row)
        except Exception:
            pass
        stamp_prompt(built)
        return built
    finally:
        if close_conn and conn is not None:
            try:
                conn.close()
            except Exception:
                pass


def _dir_is_writable(path: Path) -> bool:
    try:
        path.mkdir(parents=True, exist_ok=True)
        probe = path / ".write_probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return True
    except OSError:
        return False


def _ensure_runtime_storage() -> None:
    """Pick a writable data dir and open the SQLite schema. Not called at import."""
    global DATA_DIR, DB_PATH, UPLOAD_DIR, _storage_ready
    if _storage_ready:
        return
    preferred_data = Path(os.environ.get("TABLE_LEDGER_DATA") or (ROOT / "data"))
    preferred_uploads = Path(os.environ.get("TABLE_LEDGER_UPLOADS") or (preferred_data / "uploads"))
    data = preferred_data if _dir_is_writable(preferred_data) else Path("/tmp/blade-alien-data")
    try:
        data.mkdir(parents=True, exist_ok=True)
    except OSError:
        data = Path("/tmp/blade-alien-data")
        try:
            data.mkdir(parents=True, exist_ok=True)
        except OSError:
            pass
    uploads = preferred_uploads if _dir_is_writable(preferred_uploads) else (data / "uploads")
    try:
        uploads.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    DATA_DIR = data
    DB_PATH = data / "table_ledger.db"
    UPLOAD_DIR = uploads
    _storage_ready = True
    try:
        boot_db()
    except Exception as err:
        print("boot_db skipped:", err, flush=True)


def db():
    _ensure_runtime_storage()
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def _migrate_legacy_static_uploads(upload_dir: Path, legacy_dir: Path) -> None:
    """Move any old files out of static/uploads/ so uploads never sit under /static."""
    try:
        if legacy_dir.is_symlink():
            legacy_dir.unlink()
            return
        if not legacy_dir.is_dir():
            return
        if legacy_dir.resolve() == upload_dir.resolve():
            return
        upload_dir.mkdir(parents=True, exist_ok=True)
        for item in list(legacy_dir.iterdir()):
            if item.name in {".gitkeep", ".keep", ".DS_Store"}:
                try:
                    item.unlink()
                except OSError:
                    pass
                continue
            if item.is_file() and not item.is_symlink():
                dest = upload_dir / item.name
                if not dest.exists():
                    item.replace(dest)
                else:
                    item.unlink()
        try:
            legacy_dir.rmdir()
        except OSError:
            pass
    except OSError:
        pass


def init_db():
    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        DB_PATH.parent.mkdir(parents=True, exist_ok=True)
        UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    _migrate_legacy_static_uploads(UPLOAD_DIR, ROOT / "static" / "uploads")
    conn = db()
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS characters (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            game TEXT NOT NULL,
            char_type TEXT NOT NULL DEFAULT 'PC',
            notes TEXT DEFAULT '',
            career TEXT DEFAULT '',
            health TEXT DEFAULT '',
            stress TEXT DEFAULT '',
            sheet TEXT DEFAULT '{}',
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS campaigns (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            game TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            game TEXT NOT NULL,
            campaign_id INTEGER,
            recap TEXT DEFAULT '',
            growth_notes TEXT DEFAULT '',
            map_file TEXT,
            art_file TEXT,
            map_caption TEXT DEFAULT '',
            art_caption TEXT DEFAULT '',
            created_at TEXT NOT NULL,
            FOREIGN KEY (campaign_id) REFERENCES campaigns(id)
        );
        CREATE TABLE IF NOT EXISTS session_characters (
            session_id INTEGER NOT NULL,
            character_id INTEGER NOT NULL,
            PRIMARY KEY (session_id, character_id)
        );
        CREATE TABLE IF NOT EXISTS media (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            game TEXT NOT NULL,
            media_type TEXT NOT NULL,
            title TEXT NOT NULL,
            url TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS session_images (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER NOT NULL,
            filename TEXT NOT NULL,
            caption TEXT DEFAULT '',
            sort_order INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (session_id) REFERENCES sessions(id)
        );
        CREATE TABLE IF NOT EXISTS stories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            game TEXT NOT NULL,
            title TEXT NOT NULL,
            body TEXT DEFAULT '',
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS tarot_readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            template_id TEXT NOT NULL,
            template_name TEXT NOT NULL,
            question TEXT DEFAULT '',
            cards_json TEXT NOT NULL DEFAULT '[]',
            log_text TEXT DEFAULT '',
            owner_id INTEGER,
            table_id INTEGER,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS play_tables (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            invite_code TEXT NOT NULL UNIQUE,
            created_by INTEGER NOT NULL,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS play_members (
            table_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            role TEXT NOT NULL DEFAULT 'player',
            PRIMARY KEY (table_id, user_id),
            FOREIGN KEY (table_id) REFERENCES play_tables(id),
            FOREIGN KEY (user_id) REFERENCES users(id)
        );
        """
    )
    cols = {row[1] for row in conn.execute("PRAGMA table_info(characters)").fetchall()}
    if "portrait" not in cols:
        conn.execute("ALTER TABLE characters ADD COLUMN portrait TEXT")
    camp_cols = {row[1] for row in conn.execute("PRAGMA table_info(campaigns)").fetchall()}
    if "kind" not in camp_cols:
        conn.execute("ALTER TABLE campaigns ADD COLUMN kind TEXT NOT NULL DEFAULT 'campaign'")
    already = {row[0] for row in conn.execute("SELECT DISTINCT session_id FROM session_images").fetchall()}
    sess_cols = {row[1] for row in conn.execute("PRAGMA table_info(sessions)").fetchall()}
    if {"map_file", "art_file"} <= sess_cols:
        _map_rows = conn.execute("SELECT id, map_file, map_caption, art_file, art_caption FROM sessions").fetchall()
    else:
        _map_rows = []
    for row in _map_rows:
        if row["id"] in already:
            continue
        order = 0
        if row["map_file"]:
            conn.execute(
                "INSERT INTO session_images (session_id, filename, caption, sort_order) VALUES (?, ?, ?, ?)",
                (row["id"], row["map_file"], row["map_caption"] or "", order),
            )
            order += 1
        if row["art_file"]:
            conn.execute(
                "INSERT INTO session_images (session_id, filename, caption, sort_order) VALUES (?, ?, ?, ?)",
                (row["id"], row["art_file"], row["art_caption"] or "", order),
            )
    for table, col, spec in (
        ("characters", "table_id", "table_id INTEGER"),
        ("characters", "owner_id", "owner_id INTEGER"),
        ("campaigns", "table_id", "table_id INTEGER"),
        ("sessions", "table_id", "table_id INTEGER"),
        ("media", "table_id", "table_id INTEGER"),
        ("media", "owner_id", "owner_id INTEGER"),
        ("stories", "table_id", "table_id INTEGER"),
        ("stories", "owner_id", "owner_id INTEGER"),
        ("characters", "host_id", "host_id INTEGER"),
        ("characters", "last_table_id", "last_table_id INTEGER"),
        # Cthulhu Dreamt live Sojourn pool economy
        ("characters", "physical_pool_max", "physical_pool_max INTEGER"),
        ("characters", "physical_pool_current", "physical_pool_current INTEGER"),
        ("characters", "mental_pool_max", "mental_pool_max INTEGER"),
        ("characters", "mental_pool_current", "mental_pool_current INTEGER"),
        ("characters", "stress_level", "stress_level INTEGER DEFAULT 0"),
        ("characters", "active_wounds_conditions", "active_wounds_conditions TEXT DEFAULT '[]'"),
    ):
        cols = {row[1] for row in conn.execute(f"PRAGMA table_info({table})").fetchall()}
        if col not in cols:
            conn.execute(f"ALTER TABLE {table} ADD COLUMN {spec}")
    try:
        conn.execute(
            """
            UPDATE characters SET owner_id = (
                SELECT created_by FROM play_tables WHERE play_tables.id = characters.table_id
            ) WHERE owner_id IS NULL AND table_id IS NOT NULL
            """
        )
        conn.execute(
            """
            UPDATE stories SET owner_id = (
                SELECT created_by FROM play_tables WHERE play_tables.id = stories.table_id
            ) WHERE owner_id IS NULL AND table_id IS NOT NULL
            """
        )
        conn.execute(
            """
            UPDATE media SET owner_id = (
                SELECT created_by FROM play_tables WHERE play_tables.id = media.table_id
            ) WHERE owner_id IS NULL AND table_id IS NOT NULL
            """
        )
    except sqlite3.OperationalError as err:
        print("init_db skip owner backfill:", err, flush=True)
    try:
        for table, col, spec in (
            ("users", "display_name", "display_name TEXT DEFAULT ''"),
            ("users", "cursor_sub", "cursor_sub TEXT"),
            ("play_members", "real_name", "real_name TEXT DEFAULT ''"),
            ("play_tables", "archived", "archived INTEGER NOT NULL DEFAULT 0"),
            ("play_tables", "archived_at", "archived_at TEXT"),
            ("play_tables", "game", "game TEXT NOT NULL DEFAULT ''"),
        ):
            cols = {row[1] for row in conn.execute(f"PRAGMA table_info({table})").fetchall()}
            if col not in cols:
                conn.execute(f"ALTER TABLE {table} ADD COLUMN {spec}")
        try:
            conn.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS idx_users_cursor_sub "
                "ON users(cursor_sub) WHERE cursor_sub IS NOT NULL AND cursor_sub != ''"
            )
        except sqlite3.OperationalError:
            pass
        backfill_table_games(conn)
    except sqlite3.OperationalError as err:
        print("init_db skip table columns:", err, flush=True)
    conn.execute(
        """
        UPDATE characters SET last_table_id = table_id
        WHERE last_table_id IS NULL AND table_id IS NOT NULL
        """
    )
    try:
        conn.execute(
            """
            UPDATE characters SET host_id = (
                SELECT created_by FROM play_tables
                WHERE play_tables.id = COALESCE(characters.table_id, characters.last_table_id)
            )
            WHERE host_id IS NULL AND COALESCE(table_id, last_table_id) IS NOT NULL
            """
        )
    except sqlite3.OperationalError as err:
        print("init_db skip host backfill:", err, flush=True)
    conn.executescript(
        """
        CREATE TRIGGER IF NOT EXISTS trg_characters_host_insert
        AFTER INSERT ON characters
        WHEN NEW.table_id IS NOT NULL
        BEGIN
            UPDATE characters
            SET host_id = (SELECT created_by FROM play_tables WHERE id = NEW.table_id),
                last_table_id = NEW.table_id
            WHERE id = NEW.id;
        END;
        CREATE TRIGGER IF NOT EXISTS trg_characters_host_sit
        AFTER UPDATE OF table_id ON characters
        WHEN NEW.table_id IS NOT NULL
        BEGIN
            UPDATE characters
            SET host_id = (SELECT created_by FROM play_tables WHERE id = NEW.table_id),
                last_table_id = NEW.table_id
            WHERE id = NEW.id;
        END;
        CREATE TABLE IF NOT EXISTS admin_character_hidden (
            host_id INTEGER NOT NULL,
            character_id INTEGER NOT NULL,
            PRIMARY KEY (host_id, character_id)
        );
        CREATE TABLE IF NOT EXISTS mothership_maps (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            data_json TEXT NOT NULL DEFAULT '{}',
            owner_id INTEGER,
            table_id INTEGER,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS mothership_ships (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            frame TEXT DEFAULT '',
            armor INTEGER DEFAULT 0,
            hull_max INTEGER DEFAULT 0,
            hull_current INTEGER DEFAULT 0,
            combat INTEGER DEFAULT 0,
            speed INTEGER DEFAULT 0,
            instinct INTEGER DEFAULT 0,
            sheet_json TEXT NOT NULL DEFAULT '{}',
            text TEXT DEFAULT '',
            owner_id INTEGER,
            table_id INTEGER,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );
        """
    )
    migrate_weirdhope_eco_game_names(conn)
    # Claim any player sheets still missing a host (created before Admin linking).
    try:
        orphan_ids = [
            r["id"]
            for r in conn.execute(
                """
                SELECT id FROM characters
                WHERE host_id IS NULL
                  AND owner_id IS NOT NULL
                """
            ).fetchall()
        ]
        for cid in orphan_ids:
            claim_character_for_hosts(conn, cid)
    except Exception as err:
        print("init_db skip host claim backfill:", err, flush=True)
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS secret_wars_campaign_state (
            owner_id INTEGER NOT NULL DEFAULT 0,
            table_id INTEGER NOT NULL DEFAULT 0,
            campaign_alignment TEXT NOT NULL DEFAULT 'HERO',
            villain_sub_mode TEXT NOT NULL DEFAULT 'HERO_STANDARD',
            doom_power_mode TEXT NOT NULL DEFAULT 'ASYMMETRIC_COMMAND',
            doom_grip_pct INTEGER NOT NULL DEFAULT 78,
            hero_plot_pct INTEGER NOT NULL DEFAULT 22,
            domain_stability_json TEXT NOT NULL DEFAULT '{}',
            baron_loyalty_json TEXT NOT NULL DEFAULT '{}',
            last_event_log TEXT NOT NULL DEFAULT '',
            updated_at TEXT NOT NULL,
            PRIMARY KEY (owner_id, table_id)
        );
        """
    )
    conn.commit()
    conn.close()


def current_user_id():
    uid = session.get("user_id")
    if uid:
        return uid
    user = getattr(g, "user", None)
    if user is not None:
        try:
            return user["id"]
        except Exception:
            return None
    return None


def current_table_id():
    return session.get("table_id")


def game_key(name):
    text = (name or "").casefold()
    text = text.translate(str.maketrans({"ö": "o", "ō": "o", "é": "e", "á": "a", "ü": "u", "ä": "a"}))
    return re.sub(r"[^a-z0-9]+", "", text)


def canonical_game_name(name: str | None) -> str:
    """Map legacy WeirdHope / Eco-Mofos labels onto the single Ledger game."""
    raw = (name or "").strip()
    if not raw:
        return raw
    low = raw.casefold()
    if low in GAME_NAME_ALIASES:
        return GAME_NAME_ALIASES[low]
    # Fuzzy: any weirdhope / eco-mofos label collapses to the combined game
    if "weirdhope" in low or "weird hope" in low or "eco-mofos" in low or "eco mofos" in low:
        return WEIRDHOPE_ECO_GAME
    return raw


def same_game(a, b):
    ca, cb = canonical_game_name(a), canonical_game_name(b)
    if ca and cb and ca == cb:
        return True
    ka, kb = game_key(ca or a), game_key(cb or b)
    if not ka or not kb:
        return False
    return ka == kb or ka in kb or kb in ka



def migrate_weirdhope_eco_game_names(conn=None):
    """Rewrite legacy WeirdHope / Eco-Mofos game strings to the single Ledger name."""
    own = conn is None
    if own:
        conn = db()
    canon = WEIRDHOPE_ECO_GAME
    patterns = (
        "%weirdhope%",
        "%weird hope%",
        "%eco-mofos%",
        "%eco mofos%",
    )
    tables_cols = (
        ("characters", "game"),
        ("stories", "game"),
        ("sessions", "game"),
        ("play_tables", "game"),
        ("campaigns", "game"),
        ("media", "game"),
    )
    try:
        existing = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
    except Exception:
        existing = set()
    for table, col in tables_cols:
        if table not in existing:
            continue
        try:
            rows = conn.execute(f"SELECT id, {col} FROM {table} WHERE {col} IS NOT NULL").fetchall()
        except Exception:
            continue
        for row in rows:
            gid, gname = row[0], row[1]
            if not gname:
                continue
            fixed = canonical_game_name(gname)
            if fixed != gname:
                conn.execute(f"UPDATE {table} SET {col} = ? WHERE id = ?", (fixed, gid))
    if own:
        conn.commit()
        conn.close()


def row_game(row):
    if row is None:
        return ""
    try:
        if "game" in row.keys():
            return (row["game"] or "").strip()
    except Exception:
        pass
    return (getattr(row, "game", None) or "").strip()


def current_table_game():
    return row_game(getattr(g, "table", None))


def matching_member_table_id(conn, uid, game):
    """Open table this user belongs to whose game matches the character."""
    if not uid or not (game or "").strip():
        return None

    def table_matches(table):
        if not table:
            return False
        if "archived" in table.keys() and table["archived"]:
            return False
        table_game = row_game(table)
        return bool(table_game) and same_game(game, table_game)

    tid = current_table_id()
    if tid and is_member(conn, tid, uid):
        table = conn.execute("SELECT * FROM play_tables WHERE id = ?", (tid,)).fetchone()
        if table_matches(table):
            return tid
    rows = conn.execute(
        """
        SELECT t.*
        FROM play_tables t
        JOIN play_members m ON m.table_id = t.id
        WHERE m.user_id = ? AND COALESCE(t.archived, 0) = 0
        ORDER BY CASE WHEN t.id = ? THEN 0 ELSE 1 END, t.id DESC
        """,
        (uid, tid or 0),
    ).fetchall()
    for table in rows:
        if table_matches(table):
            return table["id"]
    return None


def sit_table_id(game=None):
    """Seat a new character at a matching table the user has joined."""
    uid = current_user_id()
    if not uid:
        return None
    char_game = (game or "").strip()
    if not char_game:
        char_game = (request.form.get("game") or "").strip()
        if char_game == "__NEW__":
            char_game = (request.form.get("new_game_name") or "").strip()
    if not char_game:
        return None
    conn = db()
    try:
        return matching_member_table_id(conn, uid, char_game)
    finally:
        conn.close()


def backfill_table_games(conn):
    cols = {row[1] for row in conn.execute("PRAGMA table_info(play_tables)").fetchall()}
    if "game" not in cols:
        return
    for table in conn.execute("SELECT id, game FROM play_tables").fetchall():
        if (table["game"] or "").strip():
            continue
        tid = table["id"]
        picked = conn.execute(
            """
            SELECT game, COUNT(*) AS n FROM characters
            WHERE table_id = ? AND TRIM(COALESCE(game, '')) != ''
            GROUP BY game ORDER BY n DESC LIMIT 1
            """,
            (tid,),
        ).fetchone()
        if not picked:
            picked = conn.execute(
                """
                SELECT game FROM sessions
                WHERE table_id = ? AND TRIM(COALESCE(game, '')) != '' AND game != 'Session'
                ORDER BY id DESC LIMIT 1
                """,
                (tid,),
            ).fetchone()
        if picked and (picked["game"] or "").strip():
            conn.execute("UPDATE play_tables SET game = ? WHERE id = ?", (picked["game"].strip(), tid))


def member_role(conn, table_id, user_id):
    if not table_id or not user_id:
        return None
    row = conn.execute(
        "SELECT role FROM play_members WHERE table_id = ? AND user_id = ?",
        (table_id, user_id),
    ).fetchone()
    return row["role"] if row else None


def is_table_host(conn, table_id, user_id):
    return member_role(conn, table_id, user_id) in ("owner", "host")


def require_table_host(conn, table_id, user_id):
    if not is_table_host(conn, table_id, user_id):
        abort(403)


def is_host_user(conn, user_id):
    """True if this account runs any table (created it or holds owner/host seat)."""
    if not user_id:
        return False
    row = conn.execute(
        """
        SELECT 1 FROM play_tables WHERE created_by = ?
        UNION
        SELECT 1 FROM play_members WHERE user_id = ? AND role IN ('owner', 'host')
        LIMIT 1
        """,
        (user_id, user_id),
    ).fetchone()
    return bool(row)


def all_host_user_ids(conn):
    rows = conn.execute(
        """
        SELECT DISTINCT uid FROM (
            SELECT created_by AS uid FROM play_tables WHERE created_by IS NOT NULL
            UNION
            SELECT user_id AS uid FROM play_members WHERE role IN ('owner', 'host')
        )
        WHERE uid IS NOT NULL
        """
    ).fetchall()
    return [r[0] for r in rows]


def resolve_host_id_for_character(conn, owner_id, table_id=None):
    """Pick which Admin account receives a new player sheet (host_id)."""
    if table_id:
        row = conn.execute(
            "SELECT created_by FROM play_tables WHERE id = ?",
            (table_id,),
        ).fetchone()
        if row and row["created_by"] and row["created_by"] != owner_id:
            return row["created_by"]
        # Table host seat (owner/host member) if created_by is the player themself.
        row = conn.execute(
            """
            SELECT user_id FROM play_members
            WHERE table_id = ? AND role IN ('owner', 'host') AND user_id != ?
            ORDER BY CASE role WHEN 'owner' THEN 0 ELSE 1 END, user_id
            LIMIT 1
            """,
            (table_id, owner_id or 0),
        ).fetchone()
        if row:
            return row["user_id"]
    if owner_id:
        row = conn.execute(
            """
            SELECT t.created_by
            FROM play_members m
            JOIN play_tables t ON t.id = m.table_id
            WHERE m.user_id = ?
              AND t.created_by IS NOT NULL
              AND t.created_by != ?
            ORDER BY COALESCE(t.archived, 0), t.id
            LIMIT 1
            """,
            (owner_id, owner_id),
        ).fetchone()
        if row and row["created_by"]:
            return row["created_by"]
    hosts = [hid for hid in all_host_user_ids(conn) if hid and hid != owner_id]
    return hosts[0] if hosts else None


def tables_hosted_by(conn, uid):
    """Table ids this account created or holds as owner/host."""
    if not uid:
        return []
    rows = conn.execute(
        """
        SELECT DISTINCT t.id
        FROM play_tables t
        LEFT JOIN play_members m ON m.table_id = t.id AND m.user_id = ?
        WHERE t.created_by = ? OR m.role IN ('owner', 'host')
        """,
        (uid, uid),
    ).fetchall()
    return [r[0] for r in rows]


def claim_character_for_hosts(conn, char_id):
    """Attach a player sheet to the relevant table host only (not every host on the server)."""
    row = conn.execute("SELECT * FROM characters WHERE id = ?", (char_id,)).fetchone()
    if not row:
        return None
    keys = row.keys()
    owner_id = row["owner_id"] if "owner_id" in keys else None
    table_id = row["table_id"] if "table_id" in keys else None
    host_id = row["host_id"] if "host_id" in keys else None
    if not host_id:
        host_id = resolve_host_id_for_character(conn, owner_id, table_id)
        if host_id:
            conn.execute(
                "UPDATE characters SET host_id = ? WHERE id = ? AND host_id IS NULL",
                (host_id, char_id),
            )
    related_hosts = set()
    if host_id:
        related_hosts.add(host_id)
    for key in ("table_id", "last_table_id"):
        tid = row[key] if key in keys else None
        if not tid:
            continue
        for hid_row in conn.execute(
            """
            SELECT DISTINCT uid FROM (
                SELECT created_by AS uid FROM play_tables WHERE id = ?
                UNION
                SELECT user_id AS uid FROM play_members
                WHERE table_id = ? AND role IN ('owner', 'host')
            )
            WHERE uid IS NOT NULL
            """,
            (tid, tid),
        ).fetchall():
            related_hosts.add(hid_row[0])
    for hid in related_hosts:
        if hid and hid != owner_id:
            admin_unhide_character(conn, hid, char_id)
    return host_id


def person_label(username, display_name=None, real_name=None):
    for value in (real_name, display_name):
        text = (value or "").strip()
        if text:
            return text
    return username or "Player"


def can_edit_character(row, uid):
    if not row or not uid:
        return False
    keys = row.keys()
    if row["owner_id"] == uid:
        return True
    if "host_id" in keys and row["host_id"] == uid:
        return True
    return False


def host_can_manage_character(conn, row, uid):
    """Owner, claimed host_id, or host of a table this sheet is (or was) seated at."""
    if can_edit_character(row, uid):
        return True
    if not row or not uid:
        return False
    keys = row.keys()
    for key in ("table_id", "last_table_id"):
        tid = row[key] if key in keys else None
        if tid and is_table_host(conn, tid, uid):
            return True
    return False


def host_can_claim_character(conn, row, uid):
    """Host may claim into Admin library only when the player is at one of their tables."""
    if host_can_manage_character(conn, row, uid):
        return True
    if not row or not uid:
        return False
    keys = row.keys()
    owner = row["owner_id"] if "owner_id" in keys else None
    if not owner or owner == uid:
        return False
    hosted = tables_hosted_by(conn, uid)
    if not hosted:
        return False
    placeholders = ",".join("?" * len(hosted))
    link = conn.execute(
        f"""
        SELECT 1 FROM play_members
        WHERE user_id = ? AND table_id IN ({placeholders})
        LIMIT 1
        """,
        (owner, *hosted),
    ).fetchone()
    return bool(link)


def admin_hide_character(conn, host_id, character_id):
    conn.execute(
        """
        INSERT OR IGNORE INTO admin_character_hidden (host_id, character_id)
        VALUES (?, ?)
        """,
        (host_id, character_id),
    )


def admin_unhide_character(conn, host_id, character_id):
    conn.execute(
        "DELETE FROM admin_character_hidden WHERE host_id = ? AND character_id = ?",
        (host_id, character_id),
    )


def admin_library_rows(conn, uid):
    """Other accounts' sheets linked to this host's tables, minus ones they hid."""
    if not uid or not is_host_user(conn, uid):
        return []
    hosted = tables_hosted_by(conn, uid)
    params = [uid, uid, uid]
    scope_sql = "c.host_id = ?"
    if hosted:
        placeholders = ",".join("?" * len(hosted))
        scope_sql = f"""(
            c.host_id = ?
            OR c.table_id IN ({placeholders})
            OR c.last_table_id IN ({placeholders})
        )"""
        params = [uid, uid, uid, *hosted, *hosted]
    return conn.execute(
        f"""
        SELECT c.*,
               u.username AS owner_username,
               u.display_name AS owner_display,
               t.name AS seated_table_name,
               t.game AS seated_table_game
        FROM characters c
        LEFT JOIN users u ON u.id = c.owner_id
        LEFT JOIN play_tables t ON t.id = c.table_id
        WHERE (c.owner_id IS NULL OR c.owner_id != ?)
          AND NOT EXISTS (
              SELECT 1 FROM admin_character_hidden h
              WHERE h.host_id = ? AND h.character_id = c.id
          )
          AND {scope_sql}
        ORDER BY c.name COLLATE NOCASE
        """,
        params,
    ).fetchall()


def host_library_rows(conn, uid):
    """Characters on this account: owned sheets plus Admin-claimed player sheets."""
    if not uid:
        return []
    return conn.execute(
        """
        SELECT c.*,
               u.username AS owner_username,
               u.display_name AS owner_display,
               t.name AS seated_table_name,
               t.game AS seated_table_game
        FROM characters c
        LEFT JOIN users u ON u.id = c.owner_id
        LEFT JOIN play_tables t ON t.id = c.table_id
        WHERE c.owner_id = ? OR c.host_id = ?
        ORDER BY
            CASE WHEN c.owner_id = ? THEN 0 ELSE 1 END,
            c.name COLLATE NOCASE
        """,
        (uid, uid, uid),
    ).fetchall()


def assert_table_member(conn, table_id, user_id):
    if not is_member(conn, table_id, user_id):
        abort(403)


def archive_play_table(conn, table_id):
    """End a run without deleting people, characters, stories, or session logs."""
    conn.execute("UPDATE characters SET table_id = NULL WHERE table_id = ?", (table_id,))
    conn.execute("UPDATE stories SET table_id = NULL WHERE table_id = ?", (table_id,))
    conn.execute(
        "UPDATE play_tables SET archived = 1, archived_at = ? WHERE id = ?",
        (datetime.utcnow().isoformat(), table_id),
    )


def unseat_user_at_table(conn, table_id, user_id):
    conn.execute(
        "UPDATE characters SET table_id = NULL WHERE table_id = ? AND owner_id = ?",
        (table_id, user_id),
    )
    conn.execute(
        "UPDATE stories SET table_id = NULL WHERE table_id = ? AND owner_id = ?",
        (table_id, user_id),
    )


def delete_play_table(conn, table_id):
    """Drop a table's play records. Characters and stories stay on their owners."""
    conn.execute("UPDATE characters SET table_id = NULL WHERE table_id = ?", (table_id,))
    conn.execute("UPDATE stories SET table_id = NULL WHERE table_id = ?", (table_id,))
    sess_ids = [
        row["id"]
        for row in conn.execute("SELECT id FROM sessions WHERE table_id = ?", (table_id,)).fetchall()
    ]
    for sid in sess_ids:
        files = conn.execute(
            "SELECT filename FROM session_images WHERE session_id = ?",
            (sid,),
        ).fetchall()
        for f in files:
            delete_upload(f["filename"])
        conn.execute("DELETE FROM session_images WHERE session_id = ?", (sid,))
        conn.execute("DELETE FROM session_characters WHERE session_id = ?", (sid,))
    conn.execute("DELETE FROM sessions WHERE table_id = ?", (table_id,))
    conn.execute("DELETE FROM campaigns WHERE table_id = ?", (table_id,))
    # Keep Media Locker links; they belong to the account, not the table.
    conn.execute("UPDATE media SET table_id = NULL WHERE table_id = ?", (table_id,))
    conn.execute("DELETE FROM play_members WHERE table_id = ?", (table_id,))
    conn.execute("DELETE FROM play_tables WHERE id = ?", (table_id,))


def new_invite_code():
    # 16 hex chars — short codes were easy to guess.
    return secrets.token_hex(8).upper()


def safe_media_url(url: str | None) -> str | None:
    """Allow only http(s) links in the Media Locker."""
    raw = (url or "").strip()
    if not raw:
        return None
    low = raw.lower()
    if low.startswith(("javascript:", "data:", "vbscript:", "file:", "blob:")):
        return None
    if raw.startswith("//"):
        raw = "https:" + raw
    if not SAFE_URL_RE.match(raw):
        return None
    return raw


def load_user(conn, user_id):
    if not user_id:
        return None
    return conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()


def _restore_user_row(conn, uid: int):
    """Re-create a users row from the session cookie if SQLite was wiped (ephemeral host)."""
    user = load_user(conn, uid)
    if user:
        return user
    raw_name = (session.get("username") or "").strip()
    if not USERNAME_RE.match(raw_name):
        raw_name = f"player_{int(uid)}"
    display = (session.get("display_name") or raw_name).strip() or raw_name
    placeholder = generate_password_hash(secrets.token_urlsafe(24))
    created = datetime.utcnow().isoformat()
    try:
        conn.execute(
            """
            INSERT INTO users (id, username, password_hash, created_at, display_name)
            VALUES (?, ?, ?, ?, ?)
            """,
            (int(uid), raw_name, placeholder, created, display),
        )
        conn.commit()
    except sqlite3.OperationalError:
        try:
            conn.execute(
                "INSERT INTO users (id, username, password_hash, created_at) VALUES (?, ?, ?, ?)",
                (int(uid), raw_name, placeholder, created),
            )
            conn.commit()
        except sqlite3.Error:
            return load_user(conn, uid)
    except sqlite3.IntegrityError:
        existing = load_user(conn, uid)
        if existing:
            return existing
        by_name = conn.execute(
            "SELECT * FROM users WHERE lower(username) = lower(?)",
            (raw_name,),
        ).fetchone()
        if by_name:
            session["user_id"] = by_name["id"]
            return by_name
        return None
    return load_user(conn, uid)


def _username_from_identity(ident: dict) -> str:
    email = str(ident.get("email") or "")
    local = email.split("@")[0] if email else ""
    name = str(ident.get("name") or "")
    for raw in (local, name):
        slug = re.sub(r"[^A-Za-z0-9_]", "_", raw)[:24]
        slug = re.sub(r"_+", "_", slug).strip("_")
        if USERNAME_RE.match(slug):
            return slug
    digest = hashlib.sha256(str(ident.get("sub") or "").encode("utf-8")).hexdigest()[:8]
    return f"player_{digest}"


def _stamp_session_from_user(user, *, remember: bool = True) -> None:
    """Keep this request signed in without wiping an existing CSRF / table cookie."""
    uid = int(user["id"])
    session["user_id"] = uid
    session.permanent = bool(remember)
    try:
        session["username"] = user["username"]
        if "display_name" in user.keys():
            session["display_name"] = user["display_name"] or user["username"]
        elif user["username"]:
            session["display_name"] = user["username"]
    except Exception:
        pass
    if not (session.get("_csrf") or "").strip():
        tok = _csrf_hmac(uid)
        session["_csrf"] = tok
        g._csrf_token = tok


def _bind_cursor_sub(conn, user, sub: str):
    if not user or not sub:
        return user
    try:
        keys = user.keys()
    except Exception:
        keys = ()
    if "cursor_sub" in keys and (user["cursor_sub"] or "") == sub:
        return user
    try:
        conn.execute("UPDATE users SET cursor_sub = ? WHERE id = ?", (sub, user["id"]))
        conn.commit()
    except sqlite3.Error:
        return user
    return load_user(conn, user["id"]) or user


def _lookup_cursor_sub(conn, sub: str):
    sub = (sub or "").strip()
    if not sub:
        return None
    try:
        return conn.execute(
            "SELECT * FROM users WHERE cursor_sub = ? AND cursor_sub != ''",
            (sub,),
        ).fetchone()
    except sqlite3.OperationalError:
        return None


def _user_from_cursor_identity(conn, ident: dict):
    sub = str(ident.get("sub") or "").strip()
    if not sub:
        return None
    row = _lookup_cursor_sub(conn, sub)
    if row:
        return row
    username = _username_from_identity(ident)
    display = (str(ident.get("name") or "").strip() or username)[:80]
    base = username
    n = 0
    while conn.execute(
        "SELECT 1 FROM users WHERE lower(username) = lower(?)",
        (username,),
    ).fetchone():
        n += 1
        suffix = str(n)
        username = (base[: max(3, 24 - len(suffix))] + suffix)[:24]
        if n > 50:
            username = f"player_{hashlib.sha256(sub.encode()).hexdigest()[:8]}"
            break
    placeholder = generate_password_hash(secrets.token_urlsafe(32))
    created = datetime.utcnow().isoformat()
    try:
        conn.execute(
            """
            INSERT INTO users (username, password_hash, created_at, display_name, cursor_sub)
            VALUES (?, ?, ?, ?, ?)
            """,
            (username, placeholder, created, display, sub),
        )
        conn.commit()
    except sqlite3.OperationalError:
        try:
            conn.execute(
                "INSERT INTO users (username, password_hash, created_at) VALUES (?, ?, ?)",
                (username, placeholder, created),
            )
            conn.commit()
            row = conn.execute(
                "SELECT * FROM users WHERE lower(username) = lower(?)",
                (username,),
            ).fetchone()
            return _bind_cursor_sub(conn, row, sub)
        except sqlite3.Error:
            return None
    except sqlite3.IntegrityError:
        existing = conn.execute(
            "SELECT * FROM users WHERE cursor_sub = ?",
            (sub,),
        ).fetchone()
        if existing:
            return existing
        return None
    return conn.execute("SELECT * FROM users WHERE cursor_sub = ?", (sub,)).fetchone()


def _attach_session_user():
    """Keep g.user from Cursor identity or the Flask cookie, including public Home."""
    uid = session.get("user_id")
    g.user = None
    g.table = None
    g.table_id = None
    g.is_table_owner = False
    g.is_host_user = False
    ident = None
    try:
        ident = cursor_identity.read_identity(request.headers)
    except Exception:
        ident = None
    if not uid and not ident:
        return None
    try:
        conn = db()
    except Exception as err:
        print("attach db:", err, flush=True)
        return None
    try:
        user = None
        if ident:
            try:
                user = _lookup_cursor_sub(conn, ident.get("sub") or "")
            except Exception as err:
                print("attach identity lookup:", err, flush=True)
                user = None
            if not user and uid:
                cookie_user = _restore_user_row(conn, int(uid))
                if cookie_user:
                    existing_sub = ""
                    try:
                        if "cursor_sub" in cookie_user.keys():
                            existing_sub = (cookie_user["cursor_sub"] or "").strip()
                    except Exception:
                        existing_sub = ""
                    if not existing_sub or existing_sub == ident.get("sub"):
                        user = _bind_cursor_sub(conn, cookie_user, ident.get("sub") or "")
            if not user:
                try:
                    user = _user_from_cursor_identity(conn, ident)
                except Exception as err:
                    print("attach identity:", err, flush=True)
                    user = None
        if not user and uid:
            user = _restore_user_row(conn, int(uid))
        if not user:
            return None
        g.user = user
        _stamp_session_from_user(user, remember=True)
        tid = session.get("table_id")
        if tid and not is_member(conn, tid, user["id"]):
            session.pop("table_id", None)
            tid = None
        g.table_id = tid
        if tid:
            g.table = conn.execute("SELECT * FROM play_tables WHERE id = ?", (tid,)).fetchone()
            g.is_table_owner = is_table_host(conn, tid, user["id"])
        g.is_host_user = is_host_user(conn, user["id"])
        return user
    except Exception as err:
        print("attach user:", err, flush=True)
        return None
    finally:
        try:
            conn.close()
        except Exception:
            pass


def is_loopback_request() -> bool:
    """True only for the machine running the app (no proxy headers)."""
    if request.headers.get("X-Forwarded-For") or request.headers.get("X-Real-IP"):
        return False
    if request.headers.get("X-Forwarded-Proto") or request.headers.get("Forwarded"):
        return False
    return (request.remote_addr or "").strip() in ("127.0.0.1", "::1", "localhost")


def local_password_reset_allowed() -> bool:
    """Unauthenticated forgot-password is off unless explicitly enabled for desktop.

    Hosted / reverse-proxy deploys often connect to Flask on 127.0.0.1 without
    forwarding client IP headers, which would make every visitor look "local".
    Require TABLE_LEDGER_LOCAL_RESET=1 and a true loopback request with no proxy
    signals. Signed-in users always use Table → Change password instead.
    """
    flag = (os.environ.get("TABLE_LEDGER_LOCAL_RESET") or "").strip().lower()
    if flag not in ("1", "true", "yes", "on"):
        return False
    if (os.environ.get("FLY_APP_NAME") or "").strip():
        return False
    return is_loopback_request()


def account_reset_token_ok(provided: str | None) -> bool:
    """Shared-token remote reset is disabled.

    A single ACCOUNT_RESET_TOKEN that can reset any username is account takeover
    if the secret leaks. Password recovery is signed-in Change password only
    (optional desktop local reset via TABLE_LEDGER_LOCAL_RESET=1).
    """
    return False


def password_matches(stored_hash: str, password: str) -> bool:
    try:
        return check_password_hash(stored_hash or "", password)
    except (ValueError, TypeError, RuntimeError):
        return False


def user_tables(conn, user_id):
    return conn.execute(
        """
        SELECT t.*, m.role
        FROM play_tables t
        JOIN play_members m ON m.table_id = t.id
        WHERE m.user_id = ?
        ORDER BY t.name
        """,
        (user_id,),
    ).fetchall()


def is_member(conn, table_id, user_id):
    if not table_id or not user_id:
        return False
    row = conn.execute(
        "SELECT 1 FROM play_members WHERE table_id = ? AND user_id = ?",
        (table_id, user_id),
    ).fetchone()
    return bool(row)


def claim_orphan_rows(conn, table_id, owner_id=None):
    """No-op: never absorb orphan campaigns/sessions/sheets onto a newly created table."""
    _ = (conn, table_id, owner_id)


def normalize_upload_basename(filename):
    """Safe basename for a file under UPLOAD_DIR, or None if invalid."""
    name = (filename or "").strip().replace("\\", "/").lstrip("/")
    if not name or name.startswith("../") or "/../" in f"/{name}/" or name.startswith("portraits/"):
        return None
    if name.startswith("uploads/"):
        name = name[len("uploads/") :]
    if not name or "/" in name or name in (".", ".."):
        return None
    return name


def portrait_upload_basename(portrait):
    """Basename of a user-uploaded portrait, or None for packaged/missing art."""
    ps = static_filename_for_portrait(portrait)
    if not ps or ps.startswith("portraits/"):
        return None
    return ps.split("/")[-1] or None


def can_view_character_row(conn, row, uid):
    """True if uid may see this character's sheet (and thus its portrait)."""
    if not row or not uid:
        return False
    keys = row.keys()
    owner = row["owner_id"] if "owner_id" in keys else None
    host_id = row["host_id"] if "host_id" in keys else None
    if owner == uid or host_id == uid:
        return True
    for key in ("table_id", "last_table_id"):
        tid = row[key] if key in keys else None
        if tid and is_member(conn, tid, uid):
            return True
    if host_can_manage_character(conn, row, uid):
        return True
    return False


def user_can_access_upload(conn, uid, filename):
    """True only when the upload is tied to a sheet or session uid may already see."""
    name = normalize_upload_basename(filename)
    if not name or not uid:
        return False
    aliases = (name, f"uploads/{name}")
    # Session photos / maps on a table the user belongs to.
    row = conn.execute(
        """
        SELECT 1
        FROM session_images i
        JOIN sessions s ON s.id = i.session_id
        JOIN play_members m ON m.table_id = s.table_id AND m.user_id = ?
        WHERE i.filename IN (?, ?)
        LIMIT 1
        """,
        (uid, aliases[0], aliases[1]),
    ).fetchone()
    if row:
        return True
    row = conn.execute(
        """
        SELECT 1
        FROM sessions s
        JOIN play_members m ON m.table_id = s.table_id AND m.user_id = ?
        WHERE s.map_file IN (?, ?) OR s.art_file IN (?, ?)
        LIMIT 1
        """,
        (uid, aliases[0], aliases[1], aliases[0], aliases[1]),
    ).fetchone()
    if row:
        return True
    # Character portraits the viewer is already allowed to open.
    candidates = conn.execute(
        """
        SELECT *
        FROM characters
        WHERE portrait IS NOT NULL
          AND TRIM(portrait) != ''
          AND (
            portrait = ?
            OR portrait = ?
            OR portrait LIKE ?
          )
        """,
        (aliases[0], aliases[1], f"%/{name}"),
    ).fetchall()
    for crow in candidates:
        if portrait_upload_basename(crow["portrait"]) != name:
            continue
        if can_view_character_row(conn, crow, uid):
            return True
    return False


def character_access_row(conn, char_id):
    uid = current_user_id()
    row = conn.execute("SELECT * FROM characters WHERE id = ?", (char_id,)).fetchone()
    if not row:
        return None
    if can_view_character_row(conn, row, uid):
        return row
    return None


def roster_chars(conn, extra_sql="", extra_params=()):
    """Characters seated at the current table, or the user's library if no table."""
    uid = current_user_id()
    tid = current_table_id()
    if tid:
        return conn.execute(
            f"SELECT * FROM characters WHERE table_id = ? {extra_sql} ORDER BY name",
            (tid, *extra_params),
        ).fetchall()
    if not uid:
        return []
    return conn.execute(
        f"SELECT * FROM characters WHERE owner_id = ? {extra_sql} ORDER BY name",
        (uid, *extra_params),
    ).fetchall()


def story_game_characters(conn, filter_sql: str):
    """Characters for a Stories picker (same-game filter).

    Includes the viewer's library, anyone seated at the open table, and — for hosts —
    every other account's matching sheet from the Admin library so Angela's corsair
    shows up in Pirate Borg (and the same for every game).
    """
    uid = current_user_id()
    by_id = {}
    for row in roster_chars(conn, filter_sql):
        by_id[row["id"]] = row
    if uid:
        for row in conn.execute(
            f"SELECT * FROM characters WHERE owner_id = ? {filter_sql} ORDER BY name",
            (uid,),
        ).fetchall():
            by_id[row["id"]] = row
        # Hosts: every other player's matching sheet (Admin library), minus hidden ones.
        if is_host_user(conn, uid):
            for row in conn.execute(
                f"""
                SELECT c.*,
                       u.username AS owner_username,
                       u.display_name AS owner_display
                FROM characters c
                LEFT JOIN users u ON u.id = c.owner_id
                WHERE (c.owner_id IS NULL OR c.owner_id != ?)
                  {filter_sql}
                  AND NOT EXISTS (
                      SELECT 1 FROM admin_character_hidden h
                      WHERE h.host_id = ? AND h.character_id = c.id
                  )
                ORDER BY c.name COLLATE NOCASE
                """,
                (uid, uid),
            ).fetchall():
                by_id[row["id"]] = row
    return sorted(by_id.values(), key=lambda r: (r["name"] or "").lower())


def story_character_sheet_for_game(conn, character_id: str | None, game_needle: str, builder):
    """Load a Characters-page sheet for a Stories generate route, same-game only."""
    cid = (character_id or "").strip()
    if cid in ("", "__NONE__", "__RANDOM__"):
        return "", ""
    try:
        cid_i = int(cid)
    except (TypeError, ValueError):
        return "", ""
    row = character_access_row(conn, cid_i)
    if not row:
        return "", ""
    game = (row["game"] or "").lower()
    needle = (game_needle or "").lower()
    if needle and needle not in game:
        return "", ""
    name = row["name"] or ""
    block = builder(
        name=name,
        sheet=as_sheet(row["sheet"]),
        notes=row["notes"] or "",
        health=row["health"],
        stress=row["stress"],
        career=row["career"],
        char_type=row["char_type"],
    )
    return name, block


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        return view(*args, **kwargs)

    return wrapped


@app.before_request
def require_account():
    endpoint = request.endpoint or ""
    path = request.path or ""
    try:
        _ensure_host_static()
    except Exception:
        pass

    # User uploads live outside static/ and are only served via /user-files/ with
    # membership/ownership checks. Block any normalized /static/uploads path too.
    norm_segments = [seg.lower() for seg in path.replace("\\", "/").split("/") if seg and seg != "."]
    if (
        len(norm_segments) >= 2
        and norm_segments[0] == "static"
        and norm_segments[1] == "uploads"
    ) or (endpoint == "static" and str((request.view_args or {}).get("filename") or "").replace("\\", "/").lstrip("/").lower().startswith("uploads")):
        abort(403)

    if endpoint == "static" or path.startswith("/static/"):
        return None

    # Attach before CSRF so a Cursor-identity viewer has user_id + token
    # on the same request (hosted SQLite is empty on cold start).
    user = _attach_session_user()

    # CSRF on every mutating request (signed-in and anonymous). Tokens come from
    # the hidden field, X-CSRF-Token header (base.html injects both), or a
    # matching csrf cookie with a same-site Origin/Referer.
    if request.method in ("POST", "PUT", "PATCH", "DELETE"):
        if endpoint not in CSRF_EXEMPT_ENDPOINTS and not path.startswith("/static/"):
            uid_sess = session.get("user_id")
            if uid_sess:
                # Keep session/_csrf aligned with the HMAC so templates and meta
                # tags emit a stable token the client can send back.
                # Do not overwrite a still-valid anonymous token on this request;
                # _validate_csrf accepts either HMAC or the session token.
                if not (session.get("_csrf") or "").strip():
                    tok = _csrf_hmac(int(uid_sess))
                    session["_csrf"] = tok
                    g._csrf_token = tok
            if not _validate_csrf():
                wants_json = (
                    request.form.get("as_json") == "1"
                    or "application/json" in (request.headers.get("Accept") or "")
                )
                ident = _request_identity()
                # A Cursor-identity viewer is still signed in even if SQLite/user_id drifted.
                signed = bool(uid_sess or ident or user)
                if not signed and endpoint not in ("login", "register", "login_reset"):
                    if wants_json:
                        return jsonify({"error": "Please sign in again."}), 401
                    flash("Please sign in again, then retry Generate.")
                    return redirect(url_for("login", next=request.path))
                if wants_json:
                    return jsonify(
                        {"error": "Missing or invalid CSRF token. Refresh and try again."}
                    ), 400
                flash(
                    "That Generate request expired. You are still signed in — "
                    "refresh Characters and try again."
                )
                ref_path = ""
                if request.referrer:
                    try:
                        rp = urlparse(request.referrer)
                        if not rp.netloc or rp.netloc.lower() == (request.host or "").lower():
                            ref_path = rp.path or ""
                    except Exception:
                        ref_path = ""
                fallback_url = url_for("characters" if signed else "login")
                return redirect(_safe_local_next(ref_path, fallback_url))

    if endpoint in OPEN_ENDPOINTS:
        return None
    if not user:
        if endpoint in ("login", "register"):
            return None
        return redirect(url_for("login", next=request.path))
    return None


@app.after_request
def harden_html_session(response):
    """Keep HTML fresh, mirror CSRF into a cookie, and stamp hidden fields into POST forms."""
    try:
        tok = getattr(g, "_csrf_token", None) or session.get("_csrf")
        if not tok and request.method == "GET" and response.content_type and "html" in (response.content_type or ""):
            # Ensure login/register GETs still mint a token + cookie for the next POST.
            try:
                tok = csrf_token()
            except Exception:
                tok = None
        if tok:
            _set_csrf_cookie(response, tok)

        ctype = response.content_type or ""
        if "html" in ctype:
            response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, private"
            response.headers["Pragma"] = "no-cache"

        if (
            tok
            and request.method == "GET"
            and "html" in ctype
            and response.status_code == 200
            and not response.direct_passthrough
        ):
            # Characters HTML can be multi‑MB; rewriting it risks OOM/timeouts behind
            # the Next publish proxy. Prefer template {% include "_csrf_field.html" %}.
            raw_len = response.content_length
            if raw_len is None:
                try:
                    raw_len = response.calculate_content_length()
                except Exception:
                    raw_len = None
            if raw_len is not None and raw_len > 1_500_000:
                return response
            data = response.get_data(as_text=True)
            if data and len(data) <= 1_500_000:
                # Stamp a hidden CSRF field into every POST form that lacks one.
                marker = f'<input type="hidden" name="_csrf" value="{tok}">'
                parts = re.split(r"(?i)(<form\b[^>]*>)", data)
                if len(parts) > 1:
                    out = [parts[0]]
                    changed = False
                    for i in range(1, len(parts), 2):
                        open_tag = parts[i]
                        rest = parts[i + 1] if i + 1 < len(parts) else ""
                        out.append(open_tag)
                        is_post = bool(re.search(r'method\s*=\s*["\']?post', open_tag, re.I))
                        head = rest[:400]
                        if is_post and 'name="_csrf"' not in head and "name='_csrf'" not in head:
                            out.append(marker)
                            changed = True
                        out.append(rest)
                    if changed:
                        response.set_data("".join(out))
    except Exception as err:
        print("harden_html_session:", err, flush=True)
    return response


@app.route("/user-files/<path:filename>")
def serve_user_file(filename):
    """Serve an upload only when the signed-in user may already see that sheet/session."""
    uid = session.get("user_id")
    if not uid:
        abort(403)
    name = normalize_upload_basename(filename)
    if not name:
        abort(404)
    upload_root = UPLOAD_DIR.resolve()
    path = (UPLOAD_DIR / name).resolve()
    if path.parent != upload_root or not path.is_file():
        abort(404)
    conn = db()
    try:
        allowed = user_can_access_upload(conn, uid, name)
    finally:
        conn.close()
    if not allowed:
        abort(403)
    return send_from_directory(upload_root, name)


@app.context_processor
def inject_account():
    try:
        user = getattr(g, "user", None)
        return {
            "current_user": user,
            "current_table": getattr(g, "table", None),
            "current_user_id": user["id"] if user else None,
            "is_table_owner": getattr(g, "is_table_owner", False),
            "is_host_user": getattr(g, "is_host_user", False),
            "same_game": same_game,
            "current_table_game": current_table_game(),
        }
    except Exception:
        return {
            "current_user": None,
            "current_table": None,
            "current_user_id": None,
            "is_table_owner": False,
            "is_host_user": False,
            "same_game": same_game,
            "current_table_game": None,
        }


class R:
    def __init__(self, row):
        for key, value in dict(row).items():
            setattr(self, key, value)


def _psycho_killa_roster(rows):
    """Characters-page Psycho-Killa subjects for the Stories killer dropdown."""
    out = []
    for row in rows:
        item = R(row)
        career = (getattr(item, "career", None) or "").strip()
        if not career:
            sheet = getattr(item, "sheet", None) or {}
            if isinstance(sheet, str):
                try:
                    sheet = json.loads(sheet)
                except Exception:
                    sheet = {}
            if isinstance(sheet, dict):
                career = str(sheet.get("Alias") or sheet.get("alias") or "").strip()
        item.career = career
        out.append(item)
    return out


class SheetChar:
    def __init__(self, row):
        self.id = row["id"]
        self.name = row["name"]
        self.game = row["game"]
        self.char_type = row["char_type"]
        self.notes = row["notes"] or ""
        self.career = row["career"] or ""
        self.health = row["health"] or ""
        self.stress = row["stress"] or ""
        keys = row.keys()
        self.portrait = row["portrait"] if "portrait" in keys else None
        self.owner_id = row["owner_id"] if "owner_id" in keys else None
        self.table_id = row["table_id"] if "table_id" in keys else None
        self.host_id = row["host_id"] if "host_id" in keys else None
        self.last_table_id = row["last_table_id"] if "last_table_id" in keys else None
        self.owner_username = row["owner_username"] if "owner_username" in keys else None
        self.owner_display = row["owner_display"] if "owner_display" in keys else None
        self.seated_table_name = row["seated_table_name"] if "seated_table_name" in keys else None
        self.seated_table_game = row["seated_table_game"] if "seated_table_game" in keys else None
        try:
            self._sheet = json.loads(row["sheet"] or "{}")
        except json.JSONDecodeError:
            self._sheet = {}

    def __getattr__(self, item):
        if item.startswith("_"):
            raise AttributeError(item)
        if item in self._sheet:
            return self._sheet[item]
        for key, value in self._sheet.items():
            if key.lower() == item.lower():
                return value
        return None


def first_nonempty_text(value):
    if isinstance(value, (list, tuple)):
        for item in value:
            text = first_nonempty_text(item)
            if text.strip():
                return text
        return ""
    if value is None:
        return ""
    return str(value)


def titled_sheet_key(key):
    specials = {
        "hp": "HP",
        "wp": "WP",
        "san": "SAN",
        "bp": "BP",
        "dr": "DR",
        "id": "ID",
        "xp": "XP",
    }
    parts = []
    for part in (key or "").split("_"):
        low = part.lower()
        if low in specials:
            parts.append(specials[low])
        else:
            parts.append(part.title() if part else part)
    return "_".join(parts)


def prefixed_rest(key, prefix):
    if not key.startswith(prefix) or len(key) <= len(prefix):
        return None
    rest = key[len(prefix):]
    if rest and rest[0].isupper():
        return rest
    return None


def put_sheet_value(dest, name, value):
    text = first_nonempty_text(value)
    existing = first_nonempty_text(dest.get(name))
    if text.strip():
        dest[name] = text
    elif name not in dest:
        dest[name] = text
    elif not existing.strip():
        dest[name] = text


def sync_weapon_fields(sheet, submitted_keys=None):
    submitted_keys = submitted_keys or set()
    skip_exact = {
        "notes",
        "career",
        "health",
        "stress",
        "name",
        "char_type",
        "portrait",
        "clear_portrait",
        "game",
    }
    skip_prefixes = ("wound_", "stab_", "cond_", "tick_", "journal", "adapt_", "abyssal_mark_")
    for key in list(submitted_keys):
        if key in skip_exact or key.startswith(skip_prefixes):
            continue
        if prefixed_rest(key, "attr_") or prefixed_rest(key, "skill_") or prefixed_rest(key, "fail_") or prefixed_rest(key, "save_"):
            continue
        picked = first_nonempty_text(sheet.get(key))
        titled = titled_sheet_key(key)
        sheet[key] = picked
        sheet[titled] = picked
        sheet["skill_" + titled] = picked


def attrs_and_skills(char: SheetChar):
    attrs = {}
    skills = {}
    prefixed = []
    generic = []
    for key, value in char._sheet.items():
        if (
            prefixed_rest(key, "attr_")
            or prefixed_rest(key, "skill_")
            or prefixed_rest(key, "fail_")
            or prefixed_rest(key, "save_")
        ):
            prefixed.append((key, value))
        else:
            generic.append((key, value))
    for key, value in prefixed:
        rest = prefixed_rest(key, "attr_")
        if rest is not None:
            put_sheet_value(attrs, rest, value)
            continue
        rest = prefixed_rest(key, "skill_")
        if rest is not None:
            put_sheet_value(skills, rest, value)
            continue
        rest = prefixed_rest(key, "fail_")
        if rest is not None:
            put_sheet_value(skills, key, value)
            put_sheet_value(skills, "fail_" + rest, value)
            continue
        rest = prefixed_rest(key, "save_")
        if rest is not None:
            put_sheet_value(attrs, "Save_" + rest, value)
            put_sheet_value(skills, "Save_" + rest, value)
            put_sheet_value(skills, key, value)
    for key, value in generic:
        put_sheet_value(attrs, key, value)
        titled = titled_sheet_key(key)
        put_sheet_value(attrs, titled, value)
        put_sheet_value(skills, titled, value)
    return attrs, skills


def save_filestorage(file, allowed=None):
    if not file or not file.filename:
        return None
    ext = Path(file.filename).suffix.lower()
    allowed = allowed if allowed is not None else ALLOWED_EXT
    if ext not in allowed:
        return None
    name = f"{datetime.utcnow().strftime('%Y%m%d%H%M%S%f')}_{secure_filename(file.filename)}"
    dest = UPLOAD_DIR / name
    file.save(dest)
    return name


def save_upload(field_name, allowed=None):
    return save_filestorage(request.files.get(field_name), allowed)


def store_session_images(conn, session_id, files, captions):
    existing = conn.execute(
        "SELECT COALESCE(MAX(sort_order), -1) FROM session_images WHERE session_id = ?",
        (session_id,),
    ).fetchone()[0]
    order = int(existing) + 1
    saved = 0
    for index, incoming in enumerate(files):
        filename = save_filestorage(incoming)
        if not filename:
            continue
        caption = captions[index] if index < len(captions) else ""
        conn.execute(
            "INSERT INTO session_images (session_id, filename, caption, sort_order) VALUES (?, ?, ?, ?)",
            (session_id, filename, (caption or "").strip(), order),
        )
        order += 1
        saved += 1
    return saved


def delete_upload(filename):
    if not filename:
        return
    # Packaged pregen art lives under static/portraits/ — never delete it.
    if str(filename).startswith("portraits/"):
        return
    path = (UPLOAD_DIR / filename).resolve()
    if path.parent != UPLOAD_DIR.resolve() or not path.is_file():
        return
    path.unlink()


def resolve_campaign_id(conn, campaign_name, game, kind="campaign", table_id=None):
    campaign_name = (campaign_name or "").strip()
    game = (game or "").strip()
    kind = (kind or "campaign").strip().lower()
    if kind not in ("campaign", "module"):
        kind = "campaign"
    tid = table_id or current_table_id()
    if not campaign_name or not game or not tid:
        return None
    existing = conn.execute(
        """
        SELECT id FROM campaigns
        WHERE name = ? AND game = ? AND COALESCE(kind, 'campaign') = ? AND table_id = ?
        """,
        (campaign_name, game, kind, tid),
    ).fetchone()
    if existing:
        return existing["id"]
    same_name = conn.execute(
        "SELECT id FROM campaigns WHERE name = ? AND game = ? AND table_id = ?",
        (campaign_name, game, tid),
    ).fetchone()
    if same_name:
        return same_name["id"]
    cur = conn.execute(
        "INSERT INTO campaigns (name, game, kind, table_id) VALUES (?, ?, ?, ?)",
        (campaign_name, game, kind, tid),
    )
    return cur.lastrowid


def session_view(row, conn):
    camp = None
    if row["campaign_id"]:
        c = conn.execute("SELECT * FROM campaigns WHERE id = ?", (row["campaign_id"],)).fetchone()
        if c:
            keys = c.keys()
            camp = {
                "id": c["id"],
                "name": c["name"],
                "game": c["game"],
                "kind": c["kind"] if "kind" in keys and c["kind"] else "campaign",
            }
    chars = conn.execute(
        """
        SELECT c.* FROM characters c
        JOIN session_characters sc ON sc.character_id = c.id
        WHERE sc.session_id = ?
        ORDER BY c.name
        """,
        (row["id"],),
    ).fetchall()
    images = [
        R(img)
        for img in conn.execute(
            "SELECT * FROM session_images WHERE session_id = ? ORDER BY sort_order, id",
            (row["id"],),
        ).fetchall()
    ]
    if not images:
        if row["map_file"]:
            images.append(R({"id": None, "filename": row["map_file"], "caption": row["map_caption"] or ""}))
        if row["art_file"]:
            images.append(R({"id": None, "filename": row["art_file"], "caption": row["art_caption"] or ""}))
    return {
        "id": row["id"],
        "game": row["game"],
        "campaign": camp,
        "recap": row["recap"] or "",
        "growth_notes": row["growth_notes"] or "",
        "map_file": row["map_file"],
        "art_file": row["art_file"],
        "map_caption": row["map_caption"] or "",
        "art_caption": row["art_caption"] or "",
        "images": images,
        "characters": [R(c) for c in chars],
    }


def game_bg_stem(raw, world=None):
    n = (raw or "").strip().lower()
    if not n or n == "all":
        return None
    if "alien" in n:
        return "alien_bg"
    if "blade runner" in n or "bladerunner" in n:
        return "bladerunner_bg"
    if "corp-borg" in n or "corp borg" in n or "corpborg" in n:
        return "corpborg_bg"
    if "cy_borg" in n or "cyborg" in n or "cy-borg" in n:
        return "cyborg_bg"
    if "dragonbane" in n:
        return "dragonbane_bg"
    if "mörk död" in n or "mork dod" in n or "morkdöd" in n:
        return "morkdod_bg"
    if "mörk" in n or "mork" in n:
        return "morkborg_bg"
    if "dreamt" in n or "dreampt" in n:
        return "cthulhudreamt_bg"
    if "call of cthulhu" in n or ("cthulhu" in n and "dream" not in n):
        return "callofcthulhu_bg"
    if "kult" in n or "divinity lost" in n:
        return "kult_bg"
    if "delta green" in n:
        return "deltagreen_bg"
    if "marvel" in n:
        return "marvel_bg"
    if "pirate" in n:
        return "pirateborg_bg"
    if "walking dead" in n:
        return "walkingdead_bg"
    if "living dead" in n:
        return "livingdead_bg"
    if "yōkai" in n or "yokai" in n:
        return "yokai_bg"
    if "miami" in n:
        return "miami86_bg"
    if "vaesen" in n:
        return "vaesen_bg"
    if "ink ribbon" in n or "inkribbon" in n:
        return "inkribbon_bg"
    if "mothership" in n:
        return "mothership_bg"
    if "gotham" in n:
        return "gotham_bg"
    if "hellspawn" in n:
        return "hellspawn_bg"
    if "kokot" in n:
        return "kokotona_bg"
    if "torque" in n:
        return "torqueborg_bg"
    if "twilight" in n:
        return "twilightsword_bg"
    if "ronin" in n:
        return "ronin_bg"
    if "frontier" in n:
        return "frontierscum_bg"
    if (
        "weirdhope" in n
        or "weird hope" in n
        or "islands of" in n
        or "island of weird" in n
        or "eco-mofos" in n
        or "eco mofos" in n
        or "ecomofos" in n
    ):
        w = (world or "").strip().lower()
        # Explicit setting wins; bare "eco-mofos" game label also maps to Eco art
        if w in ("eco", "eco-mofos", "eco_mofos", "ecomofos") or (
            not w and ("eco" in n) and ("weirdhope" not in n) and ("weird hope" not in n)
        ):
            return "ecomofos_bg"
        return "weirdhope_bg"
    if "psycho" in n:
        return "psychokilla_bg"
    if "voidbirth" in n or "void birth" in n:
        return "voidbirth_bg"
    return None


@app.route("/health")
def health():
    return "ok", 200


_HOME_FALLBACK = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>Blade Alien</title>
<style>body{font-family:sans-serif;background:#121212;color:#e0e0e0;margin:40px auto;max-width:640px}
a{color:#4da6ff}</style></head><body>
<h1>Blade Alien</h1>
<p>Choose Alien or Blade Runner. Sign in to generate characters, stories, and tarot GM influence.</p>
<p><a href="/login">Sign in</a> · <a href="/register">Create account</a> · <a href="/tutorial">Tutorial</a></p>
</body></html>"""


@app.route("/")
def home():
    try:
        return render_template("home.html")
    except Exception as err:
        print("home template failed:", err, flush=True)
        return _HOME_FALLBACK, 200, {"Content-Type": "text/html; charset=utf-8"}


@app.errorhandler(Exception)
def _unhandled_error(err):
    if isinstance(err, HTTPException):
        return err
    import traceback

    traceback.print_exc()
    if (request.path or "/") in ("/", ""):
        return _HOME_FALLBACK, 200, {"Content-Type": "text/html; charset=utf-8"}
    return (
        "<!DOCTYPE html><html><head><meta charset='utf-8'><title>Blade Alien</title></head>"
        "<body style='font-family:sans-serif;background:#121212;color:#eee;padding:40px'>"
        "<h1>Blade Alien</h1><p>That page hit an error. You are still signed in.</p>"
        "<p><a href='/' style='color:#4da6ff'>Home</a> · "
        "<a href='/characters' style='color:#4da6ff'>Characters</a></p>"
        "</body></html>",
        500,
        {"Content-Type": "text/html; charset=utf-8"},
    )


@app.route("/tutorial")
def tutorial():
    return render_template("tutorial.html")


@app.route("/campaigns", methods=["POST"])
def add_campaign():
    name = (request.form.get("name") or "").strip()
    game = (request.form.get("game") or "").strip()
    kind = (request.form.get("kind") or "campaign").strip().lower()
    if kind not in ("campaign", "module"):
        kind = "campaign"
    nxt = _safe_local_next(request.form.get("next"), url_for("sessions"))
    tid = request.form.get("table_id", type=int) or current_table_id()
    if name and game and game.lower() != "all" and tid:
        conn = db()
        if is_table_host(conn, tid, current_user_id()):
            existing = conn.execute(
                "SELECT id FROM campaigns WHERE name = ? AND game = ? AND COALESCE(kind, 'campaign') = ? AND table_id = ?",
                (name, game, kind, tid),
            ).fetchone()
            if not existing:
                conn.execute(
                    "INSERT INTO campaigns (name, game, kind, table_id) VALUES (?, ?, ?, ?)",
                    (name, game, kind, tid),
                )
                conn.commit()
        conn.close()
    return redirect(nxt)


@app.route("/campaigns/<int:id>/delete", methods=["POST"])
def delete_campaign(id):
    nxt = _safe_local_next(request.form.get("next"), url_for("sessions"))
    tid = request.form.get("table_id", type=int) or current_table_id()
    conn = db()
    if tid and is_table_host(conn, tid, current_user_id()):
        conn.execute(
            "UPDATE sessions SET campaign_id = NULL WHERE campaign_id = ? AND table_id = ?",
            (id, tid),
        )
        conn.execute("DELETE FROM campaigns WHERE id = ? AND table_id = ?", (id, tid))
        conn.commit()
    conn.close()
    return redirect(nxt)


@app.route("/backgrounds/resolve")
def resolve_background():
    game = request.args.get("game") or ""
    world = request.args.get("world") or ""
    page = request.args.get("page") or "Home"
    page = "".join(ch for ch in page if ch.isalnum()) or "Home"
    if page not in {"Home", "Characters", "CharacterSheet", "Media", "Sessions", "Stories", "Shared"}:
        page = "Home"
    stem = game_bg_stem(game, world=world)
    if not stem:
        return jsonify({"url": ""})
    aliases = [stem]
    if stem == "pirateborg_bg":
        aliases += ["pirate_borg_bg", "pirate-borg_bg", "pirateborg"]
    if stem == "twilightsword_bg":
        aliases += ["twilight_sword_bg", "twilight-sword_bg", "twilightsword", "twilight_bg"]
    folders = [page, "Shared", "Home"]
    photo_exts = [".png", ".jpg", ".jpeg", ".webp"]
    root_bg = ROOT / "static" / "Backgrounds"
    for folder in folders:
        for name in aliases:
            for ext in photo_exts:
                path = root_bg / folder / (name + ext)
                if path.is_file() and path.stat().st_size > 0:
                    return jsonify({"url": f"/static/Backgrounds/{folder}/{name}{ext}"})
            # Numbered variants e.g. weirdhope_bg_02.png
            folder_path = root_bg / folder
            if folder_path.is_dir():
                for path in sorted(folder_path.glob(name + "_*" + ".*")):
                    if path.suffix.lower() in photo_exts and path.stat().st_size > 0:
                        return jsonify({"url": f"/static/Backgrounds/{folder}/{path.name}"})
    for folder in folders:
        for name in aliases:
            path = root_bg / folder / (name + ".svg")
            if path.is_file():
                return jsonify({"url": f"/static/Backgrounds/{folder}/{name}.svg"})
    for folder in folders:
        default = root_bg / folder / "default_bg.svg"
        if default.is_file():
            return jsonify({"url": f"/static/Backgrounds/{folder}/default_bg.svg"})
    return jsonify({"url": ""})


def _active_game_preference() -> str:
    """Active Game from ?game= or tl_active_game cookie (set by the Characters bar)."""
    raw = (request.args.get("game") or request.cookies.get("tl_active_game") or "").strip()
    if not raw or raw.lower() in ("all", "all games"):
        return "All" if raw else ""
    try:
        return canonical_game_name(raw) or raw
    except Exception:
        return raw


def _wants_blade_runner_generators(active_game: str) -> bool:
    """Only ship Blade Runner HTML when Active Game is Blade Runner or All."""
    if not active_game:
        # No cookie yet — omit BR so a Mörk Borg localStorage user never gets BR chrome.
        return False
    low = active_game.strip().lower()
    if low == "all":
        return True
    return "blade" in low and "runner" in low


@app.route("/characters/generate/shared-npc", methods=["POST"])
def generate_shared_npc_character():
    from generators import shared_npcs

    raw_npc = (request.form.get("shared_npc") or "").strip()
    game = request.form.get("game") or request.form.get("new_game_name") or ""
    if game == "__NEW__":
        game = request.form.get("new_game_name") or ""
    game = canonical_game_name(game.strip()) if game else ""
    if raw_npc in ("__RANDOM__", "Random", "random"):
        picked = random.choice(shared_npcs.SHARED_NPCS)
        raw_npc = str(picked["token"])
    npc_meta = shared_npcs.lookup(raw_npc)
    if not npc_meta or not game:
        flash("Pick both a Real Life NPC and a Game to add them to your roster.")
        return redirect(url_for("characters"))
    pack = shared_npcs.generate(game, raw=raw_npc)
    conn = db()
    sit = sit_table_id(game)
    cur = conn.execute(
        """
        INSERT INTO characters (name, game, char_type, notes, career, health, stress, sheet, created_at, table_id, owner_id)
        VALUES (?, ?, 'NPC', ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            pack["name"],
            game,
            pack["notes"],
            pack["career"],
            pack["health"],
            pack["stress"],
            json.dumps(pack["sheet"]),
            datetime.utcnow().isoformat(),
            sit,
            current_user_id(),
        ),
    )
    new_id = cur.lastrowid
    claim_character_for_hosts(conn, new_id)
    conn.commit()
    conn.close()
    flash(f"Added {pack['name']} ({game} Real Life NPC) to your roster.")
    return redirect(url_for("character_sheet", id=new_id))


@app.route("/characters/generate/famous-pos-npc", methods=["POST"])
def generate_famous_pos_npc_character():
    from generators import famous_pos_npcs

    raw_pos = (request.form.get("pos_npc") or "").strip()
    game = request.form.get("game") or request.form.get("new_game_name") or ""
    if game == "__NEW__":
        game = request.form.get("new_game_name") or ""
    game = canonical_game_name(game.strip()) if game else ""
    if raw_pos in ("__RANDOM__", "Random", "random"):
        entries = famous_pos_npcs.all_entries()
        if entries:
            raw_pos = f"pos:{random.choice(entries)['id']}"
    pack = famous_pos_npcs.generate_character_pack(game, raw=raw_pos) if game else None
    if not pack or not game:
        flash("Pick both a Famous POS NPC and a Game to add them to your roster.")
        return redirect(url_for("characters"))
    conn = db()
    sit = sit_table_id(game)
    cur = conn.execute(
        """
        INSERT INTO characters (name, game, char_type, notes, career, health, stress, sheet, created_at, table_id, owner_id)
        VALUES (?, ?, 'NPC', ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            pack["name"],
            game,
            pack["notes"],
            pack["career"],
            pack["health"],
            pack["stress"],
            json.dumps(pack["sheet"]),
            datetime.utcnow().isoformat(),
            sit,
            current_user_id(),
        ),
    )
    new_id = cur.lastrowid
    claim_character_for_hosts(conn, new_id)
    conn.commit()
    conn.close()
    flash(f"Added {pack['name']} ({game} Famous POS NPC) to your roster.")
    return redirect(url_for("character_sheet", id=new_id))


@app.route("/characters", methods=["GET", "POST"])
def characters():
    conn = db()
    if request.method == "POST":
        game = request.form.get("game") or request.form.get("new_game_name") or ""
        if game == "__NEW__":
            game = request.form.get("new_game_name") or ""
        game = canonical_game_name(game.strip()) if game else game
        name = (request.form.get("name") or "").strip()
        char_type = request.form.get("char_type") or "PC"
        notes = request.form.get("notes") or ""
        if name and game:
            portrait = save_upload("portrait", PORTRAIT_EXT)
            sit = sit_table_id(game)
            if current_table_id() and not sit:
                flash("This table is one game only. The character stayed in your library.")
            elif sit:
                flash("Seated at the table and saved to the host's Admin library.")
            else:
                flash("Saved to your library and shared with the Admin host.")
            cur = conn.execute(
                """
                INSERT INTO characters (name, game, char_type, notes, career, health, stress, sheet, portrait, created_at, table_id, owner_id)
                VALUES (?, ?, ?, ?, '', '', '', '{}', ?, ?, ?, ?)
                """,
                (name, game, char_type, notes, portrait, datetime.utcnow().isoformat(), sit, current_user_id()),
            )
            claim_character_for_hosts(conn, cur.lastrowid)
            conn.commit()
        else:
            flash("Name and game are required to add a character.")
        conn.close()
        return redirect(url_for("characters"))

    filt = request.args.get("filter", "All")
    uid = current_user_id()
    tid = current_table_id()
    library_rows = []
    if uid:
        # Own sheets plus player sheets claimed onto this Admin/host account.
        library_rows = host_library_rows(conn, uid)
    seated_rows = []
    if tid:
        seated_rows = conn.execute(
            "SELECT * FROM characters WHERE table_id = ? ORDER BY name",
            (tid,),
        ).fetchall()
    admin_rows = []
    hosted_tables = []
    if uid:
        admin_rows = admin_library_rows(conn, uid)
        # Open + ended tables the host owns (ended ones can be reopened when seating).
        hosted_tables = [
            R(r)
            for r in conn.execute(
                """
                SELECT DISTINCT t.*
                FROM play_tables t
                LEFT JOIN play_members m ON m.table_id = t.id AND m.user_id = ?
                WHERE t.created_by = ?
                   OR m.role IN ('owner', 'host')
                ORDER BY COALESCE(t.archived, 0), t.name COLLATE NOCASE
                """,
                (uid, uid),
            ).fetchall()
        ]
    conn.close()
    library = [SheetChar(r) for r in library_rows]
    seated = [SheetChar(r) for r in seated_rows]
    admin_chars = [SheetChar(r) for r in admin_rows]
    if filt in ("PC", "NPC"):
        library = [c for c in library if c.char_type == filt]
        seated = [c for c in seated if c.char_type == filt]
        admin_chars = [c for c in admin_chars if c.char_type == filt]
    active_game_pref = _active_game_preference()
    show_br = _wants_blade_runner_generators(active_game_pref)
    return render_template(
        "characters.html",
        chars=library,
        library_chars=library,
        seated_chars=seated,
        admin_chars=admin_chars,
        hosted_tables=hosted_tables,
        current_user_id=uid,
        active_game_pref=active_game_pref,
        show_blade_runner_generators=show_br,
        extra_chargen=False,
        alien_careers=list(ALIEN_CAREERS.keys()),
        alien_catalog=alien_form_catalog(),
        br_archetypes=list(BR_ARCHETYPES.keys()),
        br_years=list(BR_YEARS.keys()),
        br_lists=blade_runner_public_lists(),
        br_rel_who=list(BR_REL_WHO),
        br_rel_like=list(BR_REL_LIKE),
        br_rel_now=list(BR_REL_NOW),
        br_rel_names=list(BR_REL_NAMES),
        br_rebel_archetypes=list(BR_REBEL_ARCHETYPES.keys()),
        br_rebel_origins=list(BR_REBEL_ORIGINS.keys()),
        br_rebel_lists=blade_runner_rebel_public_lists(),
        # Sheet career picker: Rebellion classes first, then LAPD.
        br_all_archetypes=(
            [f"{name} (Rebellion)" for name in BR_REBEL_ARCHETYPES.keys()]
            + [f"{name} (LAPD)" for name in BR_ARCHETYPES.keys()]
        ),
        br_rebel_rel_who=list(BR_REBEL_REL_WHO),
        br_rebel_rel_like=list(BR_REBEL_REL_LIKE),
        br_rebel_rel_now=list(BR_REBEL_REL_NOW),
        br_rebel_rel_names=list(BR_REBEL_REL_NAMES),
        br_rebel_rel_knows=list(BR_REBEL_REL_KNOWS),

        coc_occupations=list(COC_OCCUPATIONS.keys()),
        coc_ages=list(COC_AGES.keys()),
        coc_lists=call_of_cthulhu_public_lists(),
        dg_professions=list(DG_PROFESSIONS.keys()),
        dg_bonuses=list(DG_BONUSES.keys()),
        dg_lists=delta_green_public_lists(),
        db_kin=list(DB_KIN.keys()),
        db_professions=list(DB_PROFESSIONS.keys()),
        db_schools=list(DB_SCHOOLS.keys()),
        # Core Magic Classes (Animism / Elementalism / Mentalism from DB_magic1) first.
        db_magic_classes=list(
            dragonbane_public_lists().get("magic_classes") or DB_MAGIC_CLASSES
        ),
        db_lists=dragonbane_public_lists(),
        yokai_species=list(YOKAI_SPECIES.keys()),
        yokai_catalog=yokai_form_catalog(),
        kult_archetypes=list(KULT_ARCHETYPES.keys()),
        kult_dark_secrets=list(KULT_DARK_SECRETS),
        kult_disadvantages=list(KULT_DISADVANTAGES),
        kult_advantages=list(KULT_ADVANTAGES),
        kult_influences=list(KULT_INFLUENCES.keys()),
        kult_arch_data={
            name: {
                "occupations": data["occupations"],
                "dark_secrets": data["dark_secrets"],
                "disadvantages": data["disadvantages"],
                "advantages": data["advantages"],
                "auto_disadvantage": data.get("auto_disadvantage"),
                "sleeper": bool(data.get("sleeper")),
                "attr_focus": kult_attribute_focus(data),
                "suggested_attrs": kult_suggested_attribute_scores(data),
                "clothes": list(data.get("clothes") or []),
                "face": list(data.get("face") or []),
                "eyes": list(data.get("eyes") or []),
                "body": list(data.get("body") or []),
                "relations": list(data.get("relations") or []),
                "distractions": list(data.get("distractions") or []),
            }
            for name, data in KULT_ARCHETYPES.items()
        },
        cthulhu_dreamt_lists=cthulhu_dreamt_public_lists(),
        cthulhu_dreamt_catalog=cthulhu_dreamt_form_catalog(),
        ts_origins=list(TS_ORIGINS.keys()),
        ts_kins=list(TS_KINS.keys()),
        ts_ways=list(TS_WAYS.keys()),
        ts_way_data={name: list(data["feats"].keys()) for name, data in TS_WAYS.items()},
        ts_lists=twilight_sword_public_lists(),
        gotham_modes=list(gotham_profile_index().keys()),
        gotham_profiles=gotham_profile_index(),
        gotham_traits=list(GOTHAM_TRAITS.keys()),
        gotham_disads=list(GOTHAM_DISADS.keys()),
        gotham_levels=list(GOTHAM_LEVELS.keys()),
        gotham_ethics=list(GOTHAM_ETHICS.keys()),
        gotham_premade=gotham_premade.public_index(),
        gotham_premade_categories=gotham_premade.categories(),
        gotham_premade_modes=gotham_premade.modes(),
        marvel_origins=list(MARVEL_ORIGINS.keys()),
        marvel_occupations=list(MARVEL_OCCUPATIONS.keys()),
        marvel_traits=list(MARVEL_EXTRA_TRAITS),
        marvel_power_sets=list(MARVEL_POWER_SETS.keys()),
        marvel_premade=marvel_premade.public_index(),
        marvel_premade_teams=marvel_premade.teams(),
        marvel_premade_origins=marvel_premade.origins(),
        rotld_origins=["Human", "Living Dead"],
        rotld_backgrounds=rotld_backgrounds_by_origin(),
        rotld_professions=list(ROTLD_PROFESSIONS.keys()),
        rotld_classes=rotld_classes_by_origin(),
        rotld_class_names=list(ROTLD_CLASSES.keys()),
        rotld_bg_names=list(ROTLD_BACKGROUNDS.keys()),
        miami86_backgrounds=miami86_background_names(),
        miami86_name_styles=list(MIAMI86_NAME_STYLES),
        pk_lists=psycho_killa_public_lists(),
        miami86_guns=miami86_gun_names(),
        miami86_melee=miami86_melee_names(),
        miami86_armors=miami86_armor_names(),
        miami86_vehicles=miami86_vehicle_names(),
        weirdhope_lists=weirdhope_public_lists(),
        weirdhope_catalog=weirdhope_form_catalog(),
        eco_mofos_lists=eco_mofos_public_lists(),
        eco_mofos_catalog=eco_mofos_form_catalog(),
        mothership_catalog=mothership_form_catalog(),
        vaesen_classes=sorted(VAESEN_ARCHETYPES.keys()),
        vaesen_lists=vaesen_public_lists(),
        vaesen_catalog=vaesen_form_catalog(),
        vaesen_lifepath_lists=vaesen_lifepath_public_lists(),
        vaesen_lifepath_catalog=vaesen_lifepath_form_catalog(),
        twd_classes=list(TWD_ARCHETYPES.keys()),
        twd_havens=list(TWD_HAVENS.keys()),
        twd_lists=walking_dead_public_lists(),
        twd_catalog=walking_dead_form_catalog(),
        chargen_roll_instructions=chargen_roll_instructions.public_catalog(),
        chargen_ability_panels=chargen_ability_panels.public_catalog(),
    )


def _generate_keep_session(view):
    """Character generate must never 500 into a fake sign-out page."""

    @wraps(view)
    def wrapped(*args, **kwargs):
        try:
            return view(*args, **kwargs)
        except Exception:
            import traceback

            traceback.print_exc()
            flash("Character generate hit an error. You are still signed in — try again.")
            return redirect(url_for("characters"))

    return wrapped


@app.route("/characters/generate/alien", methods=["POST"])
@_generate_keep_session
def generate_alien_character():
    career = request.form.get("career") or ""
    if career in ("", "__RANDOM__"):
        career = None
    char_type = request.form.get("char_type") or "PC"
    android = request.form.get("android") == "1"
    method = request.form.get("method") or "random"
    if method not in ("random", "pointbuy"):
        method = "random"
    pregen_id = request.form.get("pregen_id") or "__NONE__"

    def _opt(name):
        raw = request.form.get(name)
        if raw is None or raw == "":
            return None
        return raw

    skill_mode = (request.form.get("skill_mode") or "random").strip()
    attr_scores = {
        stat: request.form.get(f"attr_{stat}") or ""
        for stat in ("Strength", "Agility", "Wits", "Empathy")
    }
    level2_skills = [request.form.get(f"skill_level2_{i}") or "" for i in (1, 2)]
    level1_skills = [request.form.get(f"skill_level1_{i}") or "" for i in (1, 2, 3)]
    built = stamp_background_creation(
        generate_alien(
            career_name=career,
            char_type=char_type,
            android=android,
            method=method,
            framework=_opt("framework"),
            talent=_opt("talent"),
            general_talent=_opt("general_talent"),
            homeworld=_opt("homeworld"),
            pc_name=_opt("pc_name"),
            name=_opt("name"),
            sex=_opt("sex"),
            human_or_synthetic=_opt("human_or_synthetic"),
            appearance=_opt("appearance"),
            agenda=_opt("agenda"),
            signature=_opt("signature"),
            gear1=_opt("gear1"),
            gear2=_opt("gear2"),
            extra_gear=_opt("extra_gear"),
            key_skill=_opt("key_skill"),
            pregen_id=pregen_id,
            attr_scores=attr_scores,
            skill_mode=skill_mode,
            level2_skills=level2_skills,
            level1_skills=level1_skills,
        )
    )
    return _insert_generated_character(built)


@app.route("/characters/generate/blade-runner", methods=["POST"])
@_generate_keep_session
def generate_blade_runner_character():
    def _opt_rel(key: str):
        val = request.form.get(key) or ""
        if val in ("", "__NONE__", "None", "none"):
            return None
        return val

    creator_mode = (request.form.get("creator_mode") or "replicant_rebellion").strip().lower()
    archetype = request.form.get("archetype") or ""
    if archetype in ("", "__RANDOM__"):
        archetype = None
    char_type = request.form.get("char_type") or "PC"
    dump_attr = request.form.get("dump_attr") == "1"

    if creator_mode in ("replicant_rebellion", "rebellion", "rebel", "underground"):
        origin = request.form.get("origin") or request.form.get("nature") or ""
        if origin in ("", "__RANDOM__"):
            origin = None
        # Map LAPD nature labels onto Rebellion origins when a player toggles mid-form.
        if origin == "Replicant":
            origin = None
        if origin == "Human":
            origin = "Human"
        built = stamp_background_creation(
            generate_blade_runner_rebel(
                origin=origin,
                archetype_name=archetype,
                char_type=char_type,
                dump_attr=dump_attr,
                rel_who=_opt_rel("rel_who"),
                rel_like=_opt_rel("rel_like"),
                rel_now=_opt_rel("rel_now"),
                rel_name=_opt_rel("rel_name"),
                rel_knows=_opt_rel("rel_knows"),
            )
        )
        return _insert_generated_character(built)

    nature = request.form.get("nature") or ""
    if nature in ("", "__RANDOM__"):
        nature = None
    years = request.form.get("years") or ""
    if years in ("", "__RANDOM__"):
        years = None
    attr_mode = (request.form.get("attr_mode") or "random").strip()
    skill_mode = (request.form.get("skill_mode") or "random").strip()
    dump_target = request.form.get("dump_target") or ""
    if dump_target in ("", "__RANDOM__", "__NONE__"):
        dump_target = None
    attr_increases = [request.form.get(f"attr_inc_{i}") or "" for i in range(1, 7)]
    skill_increases = [request.form.get(f"skill_inc_{i}") or "" for i in range(1, 17)]
    built = stamp_background_creation(
        generate_blade_runner(
            nature=nature,
            archetype_name=archetype,
            years_label=years,
            char_type=char_type,
            dump_attr=dump_attr,
            attr_mode=attr_mode,
            skill_mode=skill_mode,
            attr_increases=attr_increases,
            skill_increases=skill_increases,
            dump_target=dump_target,
            rel_who=_opt_rel("rel_who"),
            rel_like=_opt_rel("rel_like"),
            rel_now=_opt_rel("rel_now"),
            rel_name=_opt_rel("rel_name"),
            rel_knows=_opt_rel("rel_knows"),
        )
    )
    return _insert_generated_character(built)


@app.route("/characters/generate/call-of-cthulhu", methods=["POST"])
def generate_coc_character():
    occupation = request.form.get("occupation") or ""
    if occupation in ("", "__RANDOM__"):
        occupation = None
    era = request.form.get("era") or "1920s"
    age_band = request.form.get("age_band") or ""
    if age_band in ("", "__RANDOM__"):
        age_band = None
    char_type = request.form.get("char_type") or "PC"
    skill_mode = (request.form.get("skill_mode") or "random").strip()
    personal_skills = [request.form.get(f"personal_skill_{i}") or "" for i in range(1, 7)]
    occupation_skills = [request.form.get(f"occupation_skill_{i}") or "" for i in range(1, 9)]
    backstory_mode = (request.form.get("backstory_mode") or "random").strip()
    built = stamp_background_creation(
        generate_coc(
            occupation_name=occupation,
            char_type=char_type,
            era=era,
            age_band=age_band,
            skill_mode=skill_mode,
            personal_skills=personal_skills,
            occupation_skills=occupation_skills,
            backstory_mode=backstory_mode,
            personal_description=request.form.get("personal_description") or "",
            ideology=request.form.get("ideology") or "",
            significant_people=request.form.get("significant_people") or "",
            meaningful_locations=request.form.get("meaningful_locations") or "",
            treasured_possessions=request.form.get("treasured_possessions") or "",
            traits=request.form.get("traits") or "",
            key_connection=request.form.get("key_connection") or "",
            **origin_ancestry_kwargs(),
            **mental_condition_kwargs(),
        )
    )
    return _insert_generated_character(built)






@app.route("/characters/generate/delta-green", methods=["POST"])
def generate_delta_green_character():
    profession = request.form.get("profession") or ""
    if profession in ("", "__RANDOM__"):
        profession = None
    bonus = request.form.get("bonus") or ""
    if bonus in ("", "__RANDOM__"):
        bonus = None
    method = request.form.get("method") or "roll"
    if method not in ("roll", "well-rounded", "focused", "highly-focused"):
        method = "roll"
    char_type = request.form.get("char_type") or "PC"
    skill_mode = (request.form.get("skill_mode") or "random").strip()
    stat_mode = (request.form.get("stat_mode") or "random").strip()
    bond_mode = (request.form.get("bond_mode") or "random").strip()
    or_skill = request.form.get("or_skill") or ""
    if or_skill in ("", "__RANDOM__", "__NONE__"):
        or_skill = None
    profession_picks = [request.form.get(f"prof_pick_{i}") or "" for i in range(1, 7)]
    bond_names = [request.form.get(f"bond_{i}") or "" for i in range(1, 5)]
    attr_scores = {
        stat: request.form.get(f"attr_{stat}") or ""
        for stat in ("STR", "CON", "DEX", "INT", "POW", "CHA")
    }
    built = stamp_background_creation(
        generate_delta_green(
            profession_name=profession,
            char_type=char_type,
            method=method,
            bonus_name=bonus,
            skill_mode=skill_mode,
            stat_mode=stat_mode,
            bond_mode=bond_mode,
            or_skill=or_skill,
            profession_picks=profession_picks,
            attr_scores=attr_scores,
            bond_names=bond_names,
            **origin_ancestry_kwargs(),
            **mental_condition_kwargs(),
        )
    )
    return _insert_generated_character(built)


@app.route("/characters/generate/dragonbane", methods=["POST"])
def generate_dragonbane_character():
    kin = request.form.get("kin") or ""
    if kin in ("", "__RANDOM__"):
        kin = None
    profession = request.form.get("profession") or ""
    if profession in ("", "__RANDOM__"):
        profession = None
    age = request.form.get("age") or ""
    if age in ("", "__RANDOM__"):
        age = None
    school = request.form.get("school") or ""
    # Mage Magic Class: Random / blank / legacy None → generate picks a legal starting school.
    if school in ("", "__RANDOM__", "__NONE__", "None", "none"):
        school = None
    primary_school = request.form.get("primary_school") or ""
    if primary_school in ("", "__RANDOM__", "__NONE__"):
        primary_school = None
    craft_tool = request.form.get("craft_tool") or ""
    if craft_tool in ("", "__RANDOM__", "__NONE__"):
        craft_tool = None
    craft_heroic = request.form.get("craft_heroic") or ""
    if craft_heroic in ("", "__RANDOM__", "__NONE__"):
        craft_heroic = None
    # Non-Mage: one starting Heroic Ability (Heroic Abilities.pdf; filtered profession list).
    # Mage ignores this (Magic Class path).
    heroic_ability = request.form.get("heroic_ability") or ""
    if heroic_ability in ("", "__RANDOM__"):
        heroic_ability = None
    # Chapter 2 D20 Appearance — None / Random / explicit table row.
    appearance = request.form.get("appearance") or ""
    if appearance in ("", "__RANDOM__"):
        appearance = None
    # Gear.pdf p.27: one of three profession kits + optional D20 memento.
    gear_kit = request.form.get("gear_kit") or ""
    if gear_kit in ("", "__RANDOM__"):
        gear_kit = None
    memento_pick = request.form.get("memento") or ""
    if memento_pick in ("", "__RANDOM__"):
        memento_pick = None
    # Starting magic picks — Mage Magic Class, or Bard Harmonism (replaces Musician).
    spell_picks = [request.form.get(f"spell_{i}") or "" for i in (1, 2, 3)]
    trick_picks = [request.form.get(f"trick_{i}") or "" for i in (1, 2, 3)]
    # Stats.pdf: attribute method + skill allocation mode (legacy method=roll|assign still accepted).
    attr_method = (request.form.get("attr_method") or request.form.get("method") or "random").strip()
    skill_mode = (request.form.get("skill_mode") or "random").strip()
    attr_scores = {
        stat: request.form.get(f"attr_{stat}") or ""
        for stat in ("STR", "CON", "AGL", "INT", "WIL", "CHA")
    }
    profession_skill_picks = [request.form.get(f"prof_skill_{i}") or "" for i in range(1, 7)]
    free_skill_picks = [request.form.get(f"free_skill_{i}") or "" for i in range(1, 7)]
    method = request.form.get("method") or "roll"
    char_type = request.form.get("char_type") or "PC"
    built = generate_dragonbane(
        kin_name=kin,
        profession_name=profession,
        age_name=age,
        school_name=school,
        primary_school_name=primary_school,
        spell_picks=spell_picks,
        trick_picks=trick_picks,
        craft_tool=craft_tool,
        craft_heroic=craft_heroic,
        heroic_ability=heroic_ability,
        appearance=appearance,
        gear_kit=gear_kit,
        memento_pick=memento_pick,
        char_type=char_type,
        method=method,
        attr_method=attr_method,
        skill_mode=skill_mode,
        attr_scores=attr_scores,
        profession_skill_picks=profession_skill_picks,
        free_skill_picks=free_skill_picks,
    )
    if not built.get("portrait"):
        built["portrait"] = None
    return _insert_generated_character(built)






@app.route("/characters/generate/yokai", methods=["POST"])
def generate_yokai_character():
    def opt(key):
        val = request.form.get(key) or ""
        return None if val in ("", "__RANDOM__") else val

    char_type = request.form.get("char_type") or "PC"
    built = generate_yokai(
        name=opt("name"),
        species_name=opt("species"),
        region_name=opt("region"),
        clan_status=opt("clan_status"),
        weapon_name=opt("weapon"),
        magical_weapon_name=opt("magical_weapon"),
        magical_item_name=opt("magical_item"),
        arcane_power_name=opt("arcane_power"),
        arcane_power_2_name=opt("arcane_power_2"),
        racial_power_name=opt("racial_power"),
        char_type=char_type,
    )
    return _insert_generated_character(built)


@app.route("/characters/generate/kult", methods=["POST"])
def generate_kult_character():
    def kult_opt(key):
        """Random rolls; None skips that slot; anything else is an explicit pick."""
        val = request.form.get(key) or ""
        if val == "__NONE__":
            return "__NONE__"
        if val in ("", "__RANDOM__"):
            return None
        return val

    char_type = request.form.get("char_type") or "PC"
    raw_arch = request.form.get("archetype") or "__RANDOM__"
    # Preserve freehand (__NONE__) vs random archetype for generate().
    if raw_arch == "__NONE__":
        arch_arg = "__NONE__"
    elif raw_arch in ("", "__RANDOM__"):
        arch_arg = None
    else:
        arch_arg = raw_arch
    kult_scores = chargen_ability_panels.parse_ability_overrides(
        request.form,
        [
            "Fortitude",
            "Reflexes",
            "Willpower",
            "Charisma",
            "Coolness",
            "Intuition",
            "Perception",
            "Reason",
            "Soul",
            "Violence",
        ],
    )
    built = generate_kult(
        archetype_name=arch_arg,
        occupation=kult_opt("occupation"),
        dark_secret=kult_opt("dark_secret"),
        dis1=kult_opt("dis1"),
        dis2=kult_opt("dis2"),
        adv1=kult_opt("adv1"),
        adv2=kult_opt("adv2"),
        adv3=kult_opt("adv3"),
        influence=request.form.get("influence") or "__NONE__",
        name=request.form.get("name") or "",
        char_type=char_type,
        attr_scores=kult_scores,
    )
    return _insert_generated_character(built)




@app.route("/characters/generate/twilight-sword", methods=["POST"])
def generate_twilight_sword_character():
    def opt(key):
        val = request.form.get(key) or ""
        return None if val in ("", "__RANDOM__") else val

    def raw(key):
        return request.form.get(key) or ""

    char_type = request.form.get("char_type") or "PC"
    attr_scores = {
        "Strength": raw("attr_Strength"),
        "Agility": raw("attr_Agility"),
        "Vitality": raw("attr_Vitality"),
        "Perception": raw("attr_Perception"),
        "Will": raw("attr_Will"),
        "Knowledge": raw("attr_Knowledge"),
        "Charisma": raw("attr_Charisma"),
        "Stealth": raw("attr_Stealth"),
    }
    built = generate_twilight_sword(
        kin_name=opt("kin"),
        way_name=opt("way"),
        origin_name=opt("origin"),
        feat_name=opt("feat"),
        name=request.form.get("name") or "",
        char_type=char_type,
        weapon_1=raw("weapon_1") or raw("weapon"),
        weapon_2=raw("weapon_2"),
        armor_name=raw("armor"),
        item_name=raw("item"),
        arcane_spells=[
            raw("arcane_1"), raw("arcane_2"), raw("arcane_3"),
            raw("arcane_4"), raw("arcane_5"), raw("arcane_6"),
        ],
        blessing_spells=[
            raw("blessing_1"), raw("blessing_2"), raw("blessing_3"),
            raw("blessing_4"), raw("blessing_5"), raw("blessing_6"),
        ],
        npc_id=raw("npc_id"),
        pregen_id=raw("pregen_id") or "__NONE__",
        ability_mode=raw("ability_mode") or "allocate",
        ability_method=raw("ability_method") or "array",
        attr_scores=attr_scores,
        training_bump=opt("training_bump"),
    )
    built["portrait"] = save_upload("portrait", PORTRAIT_EXT) or built.get("portrait")
    return _insert_generated_character(built)


@app.route("/characters/generate/twilight-sword-npc", methods=["POST"])
def generate_twilight_sword_npc_character():
    npc_id = (request.form.get("npc_id") or "").strip()
    if npc_id in ("", "__NONE__", "None"):
        return redirect(url_for("characters", game="Twilight Sword"))
    built = generate_twilight_sword_npc(
        npc_id=npc_id,
        name=request.form.get("name") or "",
    )
    built["char_type"] = "NPC"
    built["portrait"] = save_upload("portrait", PORTRAIT_EXT) or built.get("portrait")
    return _insert_generated_character(built)


@app.route("/characters/generate/psycho-killa", methods=["POST"])
def generate_psycho_killa_character():
    def opt(key):
        val = request.form.get(key) or ""
        return None if val in ("", "__RANDOM__", "__NONE__") else val

    built = stamp_background_creation(
        generate_psycho_killa(
            name=request.form.get("name") or "",
            char_type=request.form.get("char_type") or "PC",
            ability=opt("ability"),
            background=opt("background"),
            alias=opt("alias"),
            alias_2=opt("alias_2"),
            lair=opt("lair"),
            relationship=opt("relationship"),
            degeneration=opt("degeneration") or "None",
            theme=opt("theme"),
        )
    )
    return _insert_generated_character(built)


@app.route("/characters/generate/psycho-killa-gm", methods=["POST"])
def generate_psycho_killa_gm_prompt():
    conn = db()
    tid = current_table_id()

    def opt(key):
        val = request.form.get(key) or ""
        return None if val in ("", "__RANDOM__", "__NONE__") else val

    pack = generate_psycho_killa_gm(
        character_id=request.form.get("character_id") or "",
        custom=request.form.get("custom") or "",
        opening_event=opt("opening_event"),
        event_while=opt("event_while"),
        conn=conn,
        table_id=tid,
        name=request.form.get("name") or "",
        char_type=request.form.get("char_type") or "PC",
        ability=opt("ability"),
        background=opt("background"),
        alias=opt("alias"),
        alias_2=opt("alias_2"),
        lair=opt("lair"),
        relationship=opt("relationship"),
        degeneration=opt("degeneration") or "None",
        theme=opt("theme"),
    )
    stamp_prompt(pack)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify({"game": pack["game"], "title": pack["title"], "text": pack["text"]})
    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (pack["game"], pack["title"], pack["text"], datetime.utcnow().isoformat(), tid, current_user_id()),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))




def _insert_generated_character(built):
    """Persist any generator output, seat if possible, and claim for Admin hosts."""
    conn = db()
    sheet = built.get("sheet") if isinstance(built.get("sheet"), dict) else {}
    sheet_json = built["sheet"] if isinstance(built.get("sheet"), str) else json.dumps(sheet or built.get("sheet") or {})
    if isinstance(built.get("sheet"), dict):
        sheet_json = json.dumps(built["sheet"])
    sit = sit_table_id(built["game"])
    owner_id = current_user_id()
    if not owner_id:
        flash("Could not save that character. Refresh Characters and try Generate again.")
        return redirect(url_for("characters"))
    phys_max = built.get("physical_pool_max", sheet.get("physical_pool_max") if isinstance(sheet, dict) else None)
    phys_cur = built.get(
        "physical_pool_current",
        sheet.get("physical_pool_current", phys_max) if isinstance(sheet, dict) else phys_max,
    )
    ment_max = built.get("mental_pool_max", sheet.get("mental_pool_max") if isinstance(sheet, dict) else None)
    ment_cur = built.get(
        "mental_pool_current",
        sheet.get("mental_pool_current", ment_max) if isinstance(sheet, dict) else ment_max,
    )
    stress_lvl = built.get(
        "stress_level",
        sheet.get("stress_level", 0) if isinstance(sheet, dict) else 0,
    )
    wounds = built.get(
        "active_wounds_conditions",
        sheet.get("active_wounds_conditions", []) if isinstance(sheet, dict) else [],
    )
    if not isinstance(wounds, str):
        wounds = json.dumps(wounds or [])
    use_pools = any(v is not None for v in (phys_max, phys_cur, ment_max, ment_cur)) or (
        isinstance(sheet, dict)
        and any(k in sheet for k in ("physical_pool_max", "mental_pool_max", "stress_level"))
    )
    if use_pools:
        cur = conn.execute(
            """
            INSERT INTO characters (
                name, game, char_type, notes, career, health, stress, sheet, portrait,
                physical_pool_max, physical_pool_current, mental_pool_max, mental_pool_current,
                stress_level, active_wounds_conditions,
                created_at, table_id, owner_id
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                built["name"],
                built["game"],
                built["char_type"],
                built.get("notes") or "",
                built.get("career") or "",
                built.get("health") or "",
                built.get("stress") or "",
                sheet_json,
                built.get("portrait"),
                phys_max,
                phys_cur,
                ment_max,
                ment_cur,
                stress_lvl if stress_lvl is not None else 0,
                wounds,
                datetime.utcnow().isoformat(),
                sit,
                owner_id,
            ),
        )
    else:
        cur = conn.execute(
            """
            INSERT INTO characters (
                name, game, char_type, notes, career, health, stress, sheet, portrait,
                created_at, table_id, owner_id
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                built["name"],
                built["game"],
                built["char_type"],
                built.get("notes") or "",
                built.get("career") or "",
                built.get("health") or "",
                built.get("stress") or "",
                sheet_json,
                built.get("portrait"),
                datetime.utcnow().isoformat(),
                sit,
                owner_id,
            ),
        )
    new_id = cur.lastrowid
    claim_character_for_hosts(conn, new_id)
    if sit:
        flash("Seated at the table and saved to the host's Admin library.")
    elif is_host_user(conn, owner_id):
        flash("Character saved on your Admin account.")
    else:
        flash("Character saved and shared with the Admin host.")
    conn.commit()
    conn.close()
    return redirect(url_for("character_sheet", id=new_id))










@app.route("/characters/generate/cthulhu-dreamt", methods=["POST"])
def generate_cthulhu_dreamt_character():
    def opt(key):
        val = request.form.get(key) or ""
        return None if val in ("", "__RANDOM__", "__NONE__", "None") else val

    built = generate_cthulhu_dreamt(
        journey_role=opt("journey_role") or opt("role"),
        specialty=opt("specialty"),
        weapon_proficiency=opt("weapon_proficiency"),
        weapon_proficiency_2=opt("weapon_proficiency_2"),
        field_of_study=(request.form.get("field_of_study") or "").strip() or None,
        name=request.form.get("name") or "",
        char_type=request.form.get("char_type") or "PC",
    )
    return _insert_generated_character(built)


@app.route("/characters/generate/gotham", methods=["POST"])
def generate_gotham_character():
    def opt(key):
        val = request.form.get(key) or ""
        return None if val in ("", "__RANDOM__") else val

    char_type = request.form.get("char_type") or "PC"
    built = stamp_background_creation(
        generate_gotham(
            mode_name=opt("mode"),
            profile_name=opt("profile"),
            trait_name=opt("trait"),
            disadvantage1=opt("disadvantage1"),
            disadvantage2=opt("disadvantage2"),
            level_name=opt("level"),
            buy_points=opt("buy_points"),
            ethics_lean=opt("ethics"),
            name=request.form.get("name") or "",
            secret_identity=request.form.get("secret_identity") or "",
            char_type=char_type,
            **origin_ancestry_kwargs(),
        )
    )
    return _insert_generated_character(built)


@app.route("/characters/generate/gotham/premade", methods=["POST"])
def generate_gotham_premade_character():
    char_type = request.form.get("char_type") or "PC"
    char_id = (request.form.get("premade_id") or "").strip()
    built = gotham_premade.from_premade(char_id, char_type=char_type)
    if not built:
        abort(400)
    return _insert_generated_character(built)






@app.route("/characters/generate/marvel/premade", methods=["POST"])
def generate_marvel_premade_character():
    char_type = request.form.get("char_type") or "PC"
    char_id = (request.form.get("premade_id") or "").strip()
    built = marvel_premade.from_premade(char_id, char_type=char_type)
    if not built:
        abort(400)
    return _insert_generated_character(built)


@app.route("/characters/generate/marvel", methods=["POST"])
def generate_marvel_character():
    def opt(key):
        val = request.form.get(key) or ""
        return None if val in ("", "__RANDOM__") else val

    char_type = request.form.get("char_type") or "PC"
    rank_raw = request.form.get("rank") or "2"
    try:
        rank = int(rank_raw)
    except (TypeError, ValueError):
        rank = 2
    built = stamp_background_creation(
        generate_marvel(
            rank=rank,
            origin_name=opt("origin"),
            occupation_name=opt("occupation"),
            extra_trait=opt("extra_trait"),
            power_set=opt("power_set"),
            extra_power_sets=[
                s
                for s in (opt("power_set_2"), opt("power_set_3"), opt("power_set_4"))
                if s
            ],
            set_count=int(opt("set_count")) if (opt("set_count") or "").isdigit() else None,
            identity=opt("identity"),
            size_pref=opt("size"),
            name=request.form.get("name") or "",
            real_name=request.form.get("real_name") or "",
            char_type=char_type,
            **origin_ancestry_kwargs(),
        )
    )
    return _insert_generated_character(built)


@app.route("/characters/generate/weirdhope", methods=["POST"])
def generate_weirdhope_character():
    def opt(key):
        val = request.form.get(key) or ""
        return None if val in ("", "__RANDOM__", "__NONE__") else val

    def force_opt(key):
        """Keep __RANDOM__ so Forced Stuff can roll a forced d666 entry."""
        val = (request.form.get(key) or "").strip()
        if val in ("", "__NONE__"):
            return None
        return val

    world = (request.form.get("world") or "weirdhope").strip().lower()
    if world in ("", "__RANDOM__", "random"):
        world = random.choice(["weirdhope", "eco-mofos"])
    char_type = (request.form.get("char_type") or "PC").strip()
    if char_type in ("", "__RANDOM__", "random"):
        char_type = random.choice(["PC", "NPC"])
    if world in ("eco", "eco-mofos", "eco_mofos", "ecomofos"):
        built = generate_eco_mofos(
            name=request.form.get("name") or "",
            char_type=char_type,
            adaptation_id=opt("adaptation"),
            burden_id=opt("burden"),
            name_code=opt("name_code"),
            name_style=opt("name_style") or "first_surname",
            age_id=opt("age"),
            hp_id=opt("hp"),
            swap_abilities=request.form.get("swap_abilities") or "__NONE__",
            force_stuff=force_opt("force_stuff"),
            force_stuff_2=force_opt("force_stuff_2"),
            force_stuff_3=force_opt("force_stuff_3"),
            str_d1=opt("str_d1"),
            str_d2=opt("str_d2"),
            dex_d1=opt("dex_d1"),
            dex_d2=opt("dex_d2"),
            wil_d1=opt("wil_d1"),
            wil_d2=opt("wil_d2"),
            luck_die=opt("luck_die"),
            juice_die=opt("juice_die"),
        )
    else:
        built = generate_weirdhope(
            name=request.form.get("name") or "",
            char_type=char_type,
            adaptation_id=opt("adaptation"),
            burden_id=opt("burden"),
            relationship_1=opt("relationship_1"),
            relationship_2=opt("relationship_2"),
            vibe_id=opt("vibe"),
            feature_id=opt("feature"),
            extra_id=opt("extra"),
            motivation_id=opt("motivation"),
            name_code=opt("name_code"),
            age_id=opt("age"),
            bionic_id=opt("bionic"),
            swap_abilities=request.form.get("swap_abilities") or "__NONE__",
            force_stuff=force_opt("force_stuff"),
            force_stuff_2=force_opt("force_stuff_2"),
            force_stuff_3=force_opt("force_stuff_3"),
            hp_die=opt("hp_die"),
            str_d1=opt("str_d1"),
            str_d2=opt("str_d2"),
            dex_d1=opt("dex_d1"),
            dex_d2=opt("dex_d2"),
            wil_d1=opt("wil_d1"),
            wil_d2=opt("wil_d2"),
            luck_die=opt("luck_die"),
            juice_die=opt("juice_die"),
            knot_die=opt("knot_die"),
        )
    built["game"] = WEIRDHOPE_ECO_GAME
    return _insert_generated_character(built)




@app.route("/characters/generate/miami-86", methods=["POST"])
def generate_miami86_character():
    def opt(key):
        val = request.form.get(key) or ""
        return None if val in ("", "__RANDOM__") else val

    char_type = request.form.get("char_type") or "PC"
    background = opt("background")
    vice_cop = request.form.get("vice_cop") == "1" or background == "Miami Vice"
    swap_two = request.form.get("swap_two") == "1"
    starting_gun = request.form.get("starting_gun") or ""
    starting_melee = request.form.get("starting_melee") or ""
    starting_armor = request.form.get("starting_armor") or ""
    starting_vehicle = request.form.get("starting_vehicle") or ""
    cocaine = request.form.get("cocaine") or ""
    extra_cash = request.form.get("extra_cash") or ""

    miami_scores = chargen_ability_panels.parse_ability_overrides(
        request.form, list(("STR", "DEX", "WIL"))
    )
    built = generate_miami86(
        background_name=background,
        name=request.form.get("name") or "",
        name_style=opt("name_style"),
        gender=opt("gender"),
        vice_cop=vice_cop,
        swap_two=swap_two,
        starting_gun=starting_gun,
        starting_melee=starting_melee,
        starting_armor=starting_armor,
        starting_vehicle=starting_vehicle,
        cocaine=cocaine,
        extra_cash=extra_cash,
        char_type=char_type,
        abilities=miami_scores,
        **origin_ancestry_kwargs(),
        **mental_condition_kwargs(),
    )
    return _insert_generated_character(built)


@app.route("/characters/generate/mothership", methods=["POST"])
def generate_mothership_character():
    char_type = request.form.get("char_type") or "PC"
    pregen_id = request.form.get("pregen_id") or "__NONE__"

    def ms_opt(key: str) -> str | None:
        val = (request.form.get(key) or "").strip()
        return val or None

    try:
        built = stamp_background_creation(
            generate_mothership(
                pregen_id=pregen_id,
                char_type=char_type,
                class_name=ms_opt("klass") or ms_opt("class_name"),
                name=request.form.get("name") or "",
                pronouns=ms_opt("pronouns"),
                loadout_id=ms_opt("loadout_id"),
                weapon=ms_opt("weapon"),
                armor=ms_opt("armor"),
                trinket=ms_opt("trinket"),
                patch=ms_opt("patch"),
                equipment=ms_opt("equipment"),
                pet=ms_opt("pet"),
                credits_mode=ms_opt("credits_mode"),
                skill_mode=ms_opt("skill_mode") or "random",
                class_pick_choices=[
                    request.form.get(f"class_pick_{i}") or "" for i in range(1, 5)
                ],
                bonus_picks=[
                    request.form.get(f"bonus_pick_{i}") or "" for i in range(1, 5)
                ],
            )
        )
    except ValueError as exc:
        flash(str(exc), "error")
        return redirect(url_for("characters"))
    return _insert_generated_character(built)


@app.route("/characters/generate/walking-dead", methods=["POST"])
def generate_walking_dead_character():
    def opt(key):
        val = request.form.get(key) or ""
        return None if val in ("", "__RANDOM__") else val

    gear_parts = request.form.getlist("gear") or []
    gear_parts = [g for g in gear_parts if g and g not in ("", "__RANDOM__")]
    gear = "||".join(gear_parts) if gear_parts else opt("gear")

    built = stamp_background_creation(
        generate_walking_dead(
            class_name=opt("klass") or opt("class_name") or opt("archetype"),
            issue=opt("issue"),
            drive=opt("drive"),
            talent=opt("talent"),
            relationship=opt("relationship"),
            first_name=opt("first_name"),
            last_name=opt("last_name"),
            gear=gear,
            haven=opt("haven"),
            pc_anchor=request.form.get("pc_anchor") or "",
            npc_anchor=request.form.get("npc_anchor") or "",
            name=request.form.get("name") or "",
            char_type=request.form.get("char_type") or "PC",
            attr_mode=(request.form.get("attr_mode") or "random").strip(),
            skill_mode=(request.form.get("skill_mode") or "random").strip(),
            attr_scores={
                stat: request.form.get(f"attr_{stat}") or ""
                for stat in ("Strength", "Agility", "Wits", "Empathy")
            },
            skill_levels={
                skill: request.form.get(f"skill_{skill}")
                or request.form.get(f"skill_{skill.replace(' ', '_')}")
                or ""
                for skill in (
                    "Close Combat",
                    "Endure",
                    "Force",
                    "Mobility",
                    "Ranged Combat",
                    "Stealth",
                    "Scout",
                    "Survival",
                    "Tech",
                    "Leadership",
                    "Manipulation",
                    "Medicine",
                )
            },
        )
    )
    return _insert_generated_character(built)


@app.route("/characters/generate/vaesen", methods=["POST"])
def generate_vaesen_character():
    def opt(key):
        val = request.form.get(key) or ""
        return None if val in ("", "__RANDOM__") else val

    gear_parts = request.form.getlist("gear") or []
    gear_parts = [g for g in gear_parts if g and g not in ("", "__RANDOM__")]
    gear = "||".join(gear_parts) if gear_parts else opt("gear")

    def shop(key):
        val = request.form.get(key) or ""
        return None if val in ("", "__NONE__") else val

    built = stamp_background_creation(
        generate_vaesen(
            class_name=opt("klass") or opt("class_name"),
            motivation=opt("motivation"),
            trauma=opt("trauma"),
            dark_secret=opt("dark_secret"),
            talent=opt("talent"),
            relationship=opt("relationship"),
            first_name=opt("first_name"),
            last_name=opt("last_name"),
            gear=gear,
            sport=opt("sport"),
            equipment=shop("equipment"),
            melee_weapon=shop("melee_weapon"),
            ranged_weapon=shop("ranged_weapon"),
            name=request.form.get("name") or "",
            gender=opt("gender"),
            char_type=request.form.get("char_type") or "PC",
            attr_mode=(request.form.get("attr_mode") or "random").strip(),
            skill_mode=(request.form.get("skill_mode") or "random").strip(),
            attr_scores={
                stat: request.form.get(f"attr_{stat}") or ""
                for stat in ("Physique", "Precision", "Logic", "Empathy")
            },
            skill_picks=[request.form.get(f"skill_pick_{i}") or "" for i in (1, 2, 3)],
            **origin_ancestry_kwargs(),
        )
    )
    return _insert_generated_character(built)


@app.route("/characters/generate/vaesen-lifepath", methods=["POST"])
def generate_vaesen_lifepath_character():
    def opt(key):
        val = request.form.get(key) or ""
        return None if val in ("", "__RANDOM__") else val

    def shop(key):
        val = request.form.get(key) or ""
        return None if val in ("", "__NONE__") else val

    built = generate_vaesen_lifepath(
        class_name=opt("social_class") or opt("klass"),
        upbringing=opt("upbringing"),
        profession=opt("profession"),
        age=opt("age") or "Young",
        life_event_1=opt("life_event_1"),
        life_event_2=opt("life_event_2"),
        life_event_3=opt("life_event_3"),
        lower_attr_1=opt("lower_attr_1"),
        lower_attr_2=opt("lower_attr_2"),
        motivation=opt("motivation"),
        trauma=opt("trauma"),
        dark_secret=opt("dark_secret"),
        talent=opt("talent"),
        extra_gear=opt("extra_gear"),
        equipment=shop("equipment"),
        melee_weapon=shop("melee_weapon"),
        ranged_weapon=shop("ranged_weapon"),
        name=request.form.get("name") or "",
        gender=opt("gender"),
        char_type=request.form.get("char_type") or "PC",
    )
    return _insert_generated_character(built)


@app.route("/characters/generate/rotld", methods=["POST"])
def generate_rotld_character():
    def opt(key):
        val = request.form.get(key) or ""
        return None if val in ("", "__RANDOM__") else val

    char_type = request.form.get("char_type") or "PC"
    method = request.form.get("method") or "array"
    if method not in ("array", "roll"):
        method = "array"
    lvl_raw = request.form.get("level") or "1"
    try:
        level = int(lvl_raw)
    except (TypeError, ValueError):
        level = 1
    built = stamp_background_creation(
        generate_rotld(
            origin_name=opt("origin"),
            background_name=opt("background"),
            profession_name=opt("profession"),
            class_name=opt("klass"),
            level=level,
            method=method,
            name=request.form.get("name") or "",
            char_type=char_type,
        )
    )
    return _insert_generated_character(built)


@app.route("/characters/<int:id>/assign", methods=["POST"])
def assign_character(id):
    conn = db()
    uid = current_user_id()
    row = conn.execute("SELECT * FROM characters WHERE id = ?", (id,)).fetchone()
    if not row or not host_can_manage_character(conn, row, uid):
        conn.close()
        abort(404)
    player_id = request.form.get("user_id", type=int)
    tid = request.form.get("table_id", type=int) or current_table_id() or row["table_id"]
    if not player_id or not tid or not is_member(conn, tid, player_id):
        conn.close()
        flash("Pick a player who is at that table.")
        return redirect(url_for("characters"))
    if not is_table_host(conn, tid, uid):
        table = conn.execute("SELECT * FROM play_tables WHERE id = ?", (tid,)).fetchone()
        if not table or table["created_by"] != uid:
            conn.close()
            abort(403)
    admin_unhide_character(conn, uid, id)
    conn.execute(
        "UPDATE characters SET owner_id = ?, host_id = COALESCE(host_id, ?) WHERE id = ?",
        (player_id, uid, id),
    )
    conn.commit()
    conn.close()
    flash("That character is assigned to the player. It stays in your admin library.")
    return redirect(url_for("characters"))


@app.route("/characters/<int:id>/admin-save", methods=["POST"])
def admin_save_character(id):
    conn = db()
    uid = current_user_id()
    row = conn.execute("SELECT * FROM characters WHERE id = ?", (id,)).fetchone()
    if not row or not uid or not host_can_claim_character(conn, row, uid):
        conn.close()
        abort(404)
    if row["owner_id"] == uid:
        conn.close()
        flash("That character is already in your own library.")
        return redirect(url_for("characters"))
    admin_unhide_character(conn, uid, id)
    conn.execute("UPDATE characters SET host_id = ? WHERE id = ?", (uid, id))
    conn.commit()
    conn.close()
    flash(f"{row['name']} is in your Admin library. The player's sheet is unchanged.")
    return redirect(url_for("characters"))


@app.route("/characters/<int:id>/admin-drop", methods=["POST"])
def admin_drop_character(id):
    conn = db()
    uid = current_user_id()
    row = conn.execute("SELECT * FROM characters WHERE id = ?", (id,)).fetchone()
    if not row or not uid or not host_can_manage_character(conn, row, uid):
        conn.close()
        abort(403)
    # Hide from this host's Admin library; keep the player's sheet and any seating.
    admin_hide_character(conn, uid, id)
    if row["host_id"] == uid:
        conn.execute(
            "UPDATE characters SET host_id = NULL WHERE id = ? AND host_id = ?",
            (id, uid),
        )
    conn.commit()
    conn.close()
    flash(f"{row['name']} left your Admin library. The player's copy is still on their account.")
    return redirect(url_for("characters"))


@app.route("/characters/<int:id>/delete", methods=["POST"])
def delete_character(id):
    conn = db()
    row = conn.execute(
        "SELECT portrait, owner_id FROM characters WHERE id = ?",
        (id,),
    ).fetchone()
    if not row or row["owner_id"] != current_user_id():
        conn.close()
        abort(404)
    if row["portrait"]:
        delete_upload(row["portrait"])
    conn.execute("DELETE FROM session_characters WHERE character_id = ?", (id,))
    conn.execute("DELETE FROM characters WHERE id = ? AND owner_id = ?", (id, current_user_id()))
    conn.commit()
    conn.close()
    return redirect(url_for("characters"))


@app.route("/characters/<int:id>/sit", methods=["POST"])
def sit_character(id):
    conn = db()
    uid = current_user_id()
    tid = request.form.get("table_id", type=int) or current_table_id()
    row = conn.execute("SELECT * FROM characters WHERE id = ?", (id,)).fetchone()
    nxt = _safe_local_next(request.form.get("next"), url_for("characters"))
    if not row:
        conn.close()
        abort(404)
    if not tid:
        conn.close()
        flash(
            f"Pick a {row['game']} table for {row['name']}, or create one on Table first."
        )
        return redirect(nxt)
    table = conn.execute("SELECT * FROM play_tables WHERE id = ?", (tid,)).fetchone()
    if not table:
        conn.close()
        flash("That table was not found.")
        return redirect(nxt)
    owns = row["owner_id"] == uid
    hosts_table = is_table_host(conn, tid, uid) or table["created_by"] == uid
    member = is_member(conn, tid, uid)
    # Owners bring their own sheet after joining; hosts may seat any other account's sheet.
    if owns:
        if not member and not hosts_table:
            conn.close()
            flash("Join that table with the invite code before bringing your character.")
            return redirect(nxt)
    elif not hosts_table or not host_can_manage_character(conn, row, uid):
        conn.close()
        flash("Only the table host can seat another player’s character.")
        return redirect(nxt)
    table_game = row_game(table)
    if table_game and not same_game(row["game"], table_game):
        conn.close()
        flash(f"That table is {table_game}. {row['name']} is {row['game']}. Characters stay in one game.")
        return redirect(nxt)
    archived = bool(table["archived"]) if "archived" in table.keys() else False
    if archived:
        if not hosts_table:
            conn.close()
            flash("That run has ended. Ask the host to reopen it before seating.")
            return redirect(nxt)
        conn.execute(
            "UPDATE play_tables SET archived = 0, archived_at = NULL WHERE id = ?",
            (tid,),
        )
        flash(f"Reopened {table['name']} and seated {row['name']}.")
    else:
        flash(f"Seated {row['name']} at {table['name']}.")
    admin_unhide_character(conn, table["created_by"], id)
    conn.execute(
        "UPDATE characters SET table_id = ?, host_id = ?, last_table_id = ? WHERE id = ?",
        (tid, table["created_by"], tid, id),
    )
    # Ensure host membership exists (created_by should already be owner).
    if hosts_table and not is_member(conn, tid, uid):
        conn.execute(
            "INSERT OR IGNORE INTO play_members (table_id, user_id, role) VALUES (?, ?, 'owner')",
            (tid, uid),
        )
    conn.commit()
    conn.close()
    return redirect(nxt)


@app.route("/characters/<int:id>/stand", methods=["POST"])
def stand_character(id):
    conn = db()
    row = conn.execute("SELECT * FROM characters WHERE id = ?", (id,)).fetchone()
    uid = current_user_id()
    if not row:
        conn.close()
        abort(404)
    owner = row["owner_id"]
    seated = row["table_id"]
    host_of_seat = False
    if seated:
        table = conn.execute("SELECT * FROM play_tables WHERE id = ?", (seated,)).fetchone()
        host_of_seat = bool(
            table
            and (
                is_table_host(conn, seated, uid)
                or table["created_by"] == uid
            )
        )
    if owner != uid and not host_of_seat:
        conn.close()
        abort(404)
    conn.execute("UPDATE characters SET table_id = NULL WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("characters"))


@app.route("/characters/<int:id>/cthulhu-dreamt/pools", methods=["POST"])
def cthulhu_dreamt_update_pools(id):
    """Live Sojourn pool economy for Cthulhu Dreamt character sheets."""
    conn = db()
    row = character_access_row(conn, id)
    if not row:
        conn.close()
        abort(404)
    game_l = (row["game"] or "").lower()
    if "dreamt" not in game_l and "dreampt" not in game_l:
        conn.close()
        return jsonify({"ok": False, "error": "Not a Cthulhu Dreamt character"}), 400
    if not host_can_manage_character(conn, row, current_user_id()):
        conn.close()
        abort(403)

    payload = request.get_json(silent=True) or {}
    # Also accept form-encoded posts from the dashboard.
    action = (payload.get("action") or request.form.get("action") or "").strip()
    pool = (payload.get("pool") or request.form.get("pool") or "physical").strip()
    try:
        amount = int(payload.get("amount") if payload.get("amount") is not None else (request.form.get("amount") or 1))
    except (TypeError, ValueError):
        amount = 1
    wound_severity = (payload.get("wound_severity") or request.form.get("wound_severity") or "").strip()
    wound_note = (payload.get("wound_note") or request.form.get("wound_note") or "").strip()

    try:
        sheet = json.loads(row["sheet"] or "{}")
    except Exception:
        sheet = {}
    if not isinstance(sheet, dict):
        sheet = {}

    result = cthulhu_dreamt_apply_pool_action(
        sheet,
        action=action,
        pool=pool,
        amount=amount,
        wound_severity=wound_severity,
        wound_note=wound_note,
    )
    eco = {k: result[k] for k in (
        "physical_pool_max",
        "physical_pool_current",
        "mental_pool_max",
        "mental_pool_current",
        "stress_level",
        "active_wounds_conditions",
        "physical_at_limit",
        "mental_at_limit",
        "at_limit",
        "overexertion",
        "limit_reached",
        "warning",
        "error",
    )}
    health = f"{eco['physical_pool_current']}/{eco['physical_pool_max']}"
    stress = str(eco["stress_level"])
    conn.execute(
        """
        UPDATE characters
        SET sheet = ?, health = ?, stress = ?,
            physical_pool_max = ?, physical_pool_current = ?,
            mental_pool_max = ?, mental_pool_current = ?,
            stress_level = ?, active_wounds_conditions = ?
        WHERE id = ?
        """,
        (
            json.dumps(sheet),
            health,
            stress,
            eco["physical_pool_max"],
            eco["physical_pool_current"],
            eco["mental_pool_max"],
            eco["mental_pool_current"],
            eco["stress_level"],
            json.dumps(eco["active_wounds_conditions"]),
            id,
        ),
    )
    conn.commit()
    conn.close()
    return jsonify({"ok": True, **eco})


@app.route("/characters/<int:id>", methods=["GET", "POST"])
def character_sheet(id):
    conn = db()
    row = character_access_row(conn, id)
    if not row:
        conn.close()
        abort(404)

    if request.method == "POST":
        # View access (tablemates) is not enough — only owners / linked hosts may edit.
        if not host_can_manage_character(conn, row, current_user_id()):
            conn.close()
            abort(403)
        sheet = json.loads(row["sheet"] or "{}")
        skip_keys = {
            "game",
            "name",
            "char_type",
            "clear_portrait",
            "journal_new",
            "journal_add",
            "journal_delete",
            "journal_clear",
        }
        for key in request.form:
            if key in skip_keys:
                continue
            values = request.form.getlist(key)
            nonempty = [v for v in values if (v or "").strip()]
            sheet[key] = nonempty[0] if nonempty else (values[0] if values else "")
        # Mental Condition select may post as Mental_Condition or mental_condition
        if "Mental_Condition" in request.form or "mental_condition" in request.form:
            raw_mc = request.form.get("Mental_Condition") or request.form.get("mental_condition") or ""
            sheet["Mental_Condition"] = raw_mc
            sheet["mental_condition"] = raw_mc
            mental_conditions.sync_sheet_from_form(sheet)
        # Character Creation background tables (Heinrich Guide)
        if any(fid in request.form for fid in background_tables.FIELD_IDS):
            for field_id in background_tables.FIELD_IDS:
                if field_id not in request.form:
                    continue
                raw_bg = request.form.get(field_id) or ""
                key = background_tables.sheet_key(field_id)
                sheet[key] = raw_bg
                sheet[field_id] = raw_bg
            background_tables.sync_sheet_from_form(sheet)
        sync_weapon_fields(sheet, set(request.form.keys()))
        journal = sheet.get("journal")
        if not isinstance(journal, list):
            journal = []
        if request.form.get("journal_add"):
            text = (request.form.get("journal_new") or "").strip()
            if text:
                journal.append(
                    {
                        "id": datetime.utcnow().strftime("%Y%m%d%H%M%S%f"),
                        "text": text,
                        "at": datetime.utcnow().strftime("%Y-%m-%d %H:%M"),
                    }
                )
        elif request.form.get("journal_delete"):
            jid = request.form.get("journal_delete") or ""
            journal = [n for n in journal if str(n.get("id")) != str(jid)]
        elif request.form.get("journal_clear"):
            journal = []
        sheet["journal"] = journal
        for key in list(sheet.keys()):
            if (
                key.startswith("wound_")
                or key.startswith("stab_")
                or key.startswith("fail_")
                or key.startswith("adapt_")
                or key.startswith("cond_")
                or key.startswith("Armour_")
                or key.startswith("Burden_")
                or key == "Deprived"
            ):
                if key not in request.form:
                    sheet[key] = ""
        def posted_text(name, fallback=""):
            values = request.form.getlist(name)
            nonempty = [v for v in values if (v or "").strip()]
            if nonempty:
                return nonempty[0]
            if name in request.form:
                return values[0] if values else ""
            return fallback or ""

        if "cargo" in request.form:
            notes = posted_text("cargo")
            sheet["cargo"] = notes
            sheet["Cargo"] = notes
        else:
            notes = posted_text("notes", row["notes"] or "")
        if "equipment" in request.form:
            pack = posted_text("equipment")
            sheet["equipment"] = pack
            sheet["Equipment"] = pack
            sheet["skill_Equipment"] = pack
        career = posted_text("career", row["career"] or "")
        health = posted_text("health", row["health"] or "")
        stress = posted_text("stress", row["stress"] or "")
        # Island of WeirdHope / Eco-Mofos: HP + Juice drive health/stress; mirror attr_* onto sheet keys
        if same_game(row["game"], WEIRDHOPE_ECO_GAME):
            hp_val = (
                posted_text("attr_HP")
                or (sheet.get("attr_HP") or sheet.get("HP") or "")
            ).strip()
            juice_val = (
                posted_text("attr_Juice")
                or (sheet.get("attr_Juice") or sheet.get("Juice") or "")
            ).strip()
            if hp_val:
                sheet["HP"] = hp_val.split("/")[0].strip()
                sheet["attr_HP"] = sheet["HP"]
                health = hp_val if "/" in hp_val else f"{sheet['HP']} / {sheet['HP']}"
            if juice_val:
                sheet["Juice"] = juice_val
                sheet["attr_Juice"] = juice_val
                stress = juice_val
            for stat in ("STR", "DEX", "WIL"):
                posted = posted_text(f"attr_{stat}")
                if posted:
                    sheet[stat] = posted
                    sheet[f"attr_{stat}"] = posted
            luck = posted_text("attr_Luck")
            if luck:
                sheet["Luck"] = luck
                sheet["attr_Luck"] = luck
            world = posted_text("World", sheet.get("World") or "")
            if world:
                sheet["World"] = world
        # Cthulhu Dreamt live pools (form fields mirror into sheet + columns).
        cd_pool_cols = {
            "physical_pool_max": None,
            "physical_pool_current": None,
            "mental_pool_max": None,
            "mental_pool_current": None,
            "stress_level": None,
            "active_wounds_conditions": None,
        }
        game_l = (row["game"] or "").lower()
        if "dreamt" in game_l or "dreampt" in game_l:
            for key in (
                "physical_pool_max",
                "physical_pool_current",
                "mental_pool_max",
                "mental_pool_current",
                "stress_level",
            ):
                if key in request.form:
                    try:
                        sheet[key] = int(str(request.form.get(key) or "0").strip() or 0)
                    except ValueError:
                        pass
            if "active_wounds_conditions" in request.form:
                raw_w = (request.form.get("active_wounds_conditions") or "").strip()
                try:
                    sheet["active_wounds_conditions"] = json.loads(raw_w) if raw_w.startswith("[") else raw_w
                except Exception:
                    sheet["active_wounds_conditions"] = raw_w
            eco = cthulhu_dreamt_normalize_pools(sheet, row=row)
            for k, v in eco.items():
                if k in (
                    "physical_pool_max",
                    "physical_pool_current",
                    "mental_pool_max",
                    "mental_pool_current",
                    "stress_level",
                    "active_wounds_conditions",
                ):
                    sheet[k] = v
                    cd_pool_cols[k] = v if k != "active_wounds_conditions" else json.dumps(v)
            health = f"{eco['physical_pool_current']}/{eco['physical_pool_max']}"
            stress = str(eco["stress_level"])
        new_name = (request.form.get("name") or row["name"]).strip() or row["name"]
        new_type = request.form.get("char_type") or row["char_type"]
        if new_type not in ("PC", "NPC"):
            new_type = row["char_type"]
        portrait = row["portrait"] if "portrait" in row.keys() else None
        uploaded = save_upload("portrait", PORTRAIT_EXT)
        if uploaded:
            delete_upload(portrait)
            portrait = uploaded
        elif request.form.get("clear_portrait"):
            delete_upload(portrait)
            portrait = None
        if cd_pool_cols["physical_pool_max"] is not None:
            conn.execute(
                """
                UPDATE characters
                SET name = ?, char_type = ?, notes = ?, career = ?, health = ?, stress = ?, sheet = ?, portrait = ?,
                    physical_pool_max = ?, physical_pool_current = ?, mental_pool_max = ?, mental_pool_current = ?,
                    stress_level = ?, active_wounds_conditions = ?
                WHERE id = ?
                """,
                (
                    new_name,
                    new_type,
                    notes,
                    career,
                    health,
                    stress,
                    json.dumps(sheet),
                    portrait,
                    cd_pool_cols["physical_pool_max"],
                    cd_pool_cols["physical_pool_current"],
                    cd_pool_cols["mental_pool_max"],
                    cd_pool_cols["mental_pool_current"],
                    cd_pool_cols["stress_level"],
                    cd_pool_cols["active_wounds_conditions"],
                    id,
                ),
            )
        else:
            conn.execute(
                """
                UPDATE characters
                SET name = ?, char_type = ?, notes = ?, career = ?, health = ?, stress = ?, sheet = ?, portrait = ?
                WHERE id = ?
                """,
                (new_name, new_type, notes, career, health, stress, json.dumps(sheet), portrait, id),
            )
        conn.commit()
        conn.close()
        return redirect(url_for("character_sheet", id=id))

    char = SheetChar(row)
    attrs, skills = attrs_and_skills(char)
    raw_journal = char._sheet.get("journal") if isinstance(char._sheet, dict) else []
    journal = raw_journal if isinstance(raw_journal, list) else []
    cd_pools = None
    game_l = (row["game"] or "").lower()
    if "dreamt" in game_l or "dreampt" in game_l:
        cd_pools = cthulhu_dreamt_normalize_pools(
            char._sheet if isinstance(char._sheet, dict) else {},
            row=row,
        )
    conn.close()
    try:
        return render_template(
        "character_sheet.html",
        char=char,
        journal=journal,
        attrs=attrs,
        skills=skills,
        safe_attrs=attrs,
        safe_skills=skills,
        cd_pools=cd_pools,
        cd_wound_severities=list(CTHULHU_DREAMT_WOUNDS),
        ts_lists=twilight_sword_public_lists(),
        yokai_catalog=yokai_form_catalog(),
        miami_catalog=miami86_form_catalog(),
        pk_lists=psycho_killa_public_lists(),
        alien_careers=list(ALIEN_CAREERS.keys()),
        alien_catalog=alien_form_catalog(),
        br_archetypes=list(BR_ARCHETYPES.keys()),
        br_rebel_archetypes=list(BR_REBEL_ARCHETYPES.keys()),
        br_all_archetypes=(
            [f"{name} (Rebellion)" for name in BR_REBEL_ARCHETYPES.keys()]
            + [f"{name} (LAPD)" for name in BR_ARCHETYPES.keys()]
        ),
        br_natures=["Human", "Replicant"],
        br_rebel_origins=list(BR_REBEL_ORIGINS.keys()),
        coc_occupations=list(COC_OCCUPATIONS.keys()),
        dg_professions=list(DG_PROFESSIONS.keys()),
        db_kin=list(DB_KIN.keys()),
        db_professions=list(DB_PROFESSIONS.keys()),
        db_schools=list(DB_SCHOOLS.keys()),
        db_magic_classes=list(
            dragonbane_public_lists().get("magic_classes") or DB_MAGIC_CLASSES
        ),
        db_lists=dragonbane_public_lists(),
        gotham_catalog=gotham_form_catalog(),
        kult_archetypes=list(KULT_ARCHETYPES.keys()),
        kult_dark_secrets=list(KULT_DARK_SECRETS),
        kult_disadvantages=list(KULT_DISADVANTAGES),
        kult_advantages=list(KULT_ADVANTAGES),
        kult_arch_data={
            name: {
                "occupations": data["occupations"],
                "dark_secrets": data["dark_secrets"],
                "disadvantages": data["disadvantages"],
                "advantages": data["advantages"],
                "auto_disadvantage": data.get("auto_disadvantage"),
                "sleeper": bool(data.get("sleeper")),
                "attr_focus": kult_attribute_focus(data),
                "suggested_attrs": kult_suggested_attribute_scores(data),
                "clothes": list(data.get("clothes") or []),
                "face": list(data.get("face") or []),
                "eyes": list(data.get("eyes") or []),
                "body": list(data.get("body") or []),
                "relations": list(data.get("relations") or []),
                "distractions": list(data.get("distractions") or []),
            }
            for name, data in KULT_ARCHETYPES.items()
        },
        gotham_traits=list(GOTHAM_TRAITS.keys()),
        gotham_disads=list(GOTHAM_DISADS.keys()),
        gotham_levels=list(GOTHAM_LEVELS.keys()),
        gotham_ethics=list(GOTHAM_ETHICS.keys()),
        gotham_profiles=gotham_profile_index(),
        marvel_origins=list(MARVEL_ORIGINS.keys()),
        marvel_occupations=list(MARVEL_OCCUPATIONS.keys()),
        marvel_traits=list(MARVEL_EXTRA_TRAITS),
        marvel_power_sets=list(MARVEL_POWER_SETS.keys()),
        rotld_origins=["Human", "Living Dead"],
        rotld_professions=list(ROTLD_PROFESSIONS.keys()),
        rotld_class_names=list(ROTLD_CLASSES.keys()),
        rotld_bg_names=list(ROTLD_BACKGROUNDS.keys()),
        miami86_traits=MIAMI86_TRAITS,
        vaesen_classes=sorted(VAESEN_ARCHETYPES.keys()),
        vaesen_lists=vaesen_public_lists(),
        vaesen_catalog=vaesen_form_catalog(),
        vaesen_lifepath_lists=vaesen_lifepath_public_lists(),
        vaesen_lifepath_catalog=vaesen_lifepath_form_catalog(),
        twd_classes=list(TWD_ARCHETYPES.keys()),
        twd_havens=list(TWD_HAVENS.keys()),
        twd_lists=walking_dead_public_lists(),
        twd_catalog=walking_dead_form_catalog(),
        weirdhope_catalog=weirdhope_form_catalog(),
        eco_mofos_catalog=eco_mofos_form_catalog(),
        )
    except HTTPException:
        raise
    except Exception:
        import traceback

        traceback.print_exc()
        flash("Could not open that character sheet. You are still signed in — open it from Characters.")
        return redirect(url_for("characters"))


def insert_session_log(conn, table_id, game, recap, growth_notes="", campaign_id=None, character_ids=None):
    cur = conn.execute(
        """
        INSERT INTO sessions (game, campaign_id, recap, growth_notes, map_file, art_file, map_caption, art_caption, created_at, table_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            (game or "").strip() or "Session",
            campaign_id,
            recap or "",
            growth_notes or "",
            None,
            None,
            "",
            "",
            datetime.utcnow().isoformat(),
            table_id,
        ),
    )
    sid = cur.lastrowid
    files = request.files.getlist("session_images")
    captions = request.form.getlist("session_image_captions")
    store_session_images(conn, sid, files, captions)
    stored = conn.execute(
        "SELECT filename, caption FROM session_images WHERE session_id = ? ORDER BY sort_order, id",
        (sid,),
    ).fetchall()
    if stored:
        map_file = stored[0]["filename"]
        map_caption = stored[0]["caption"] or ""
        art_file = stored[1]["filename"] if len(stored) > 1 else None
        art_caption = stored[1]["caption"] if len(stored) > 1 else ""
        conn.execute(
            "UPDATE sessions SET map_file = ?, art_file = ?, map_caption = ?, art_caption = ? WHERE id = ?",
            (map_file, art_file, map_caption, art_caption or "", sid),
        )
    ids = character_ids if character_ids is not None else request.form.getlist("character_ids")
    if not ids:
        ids = [
            str(row["id"])
            for row in conn.execute(
                "SELECT id FROM characters WHERE table_id = ? OR last_table_id = ?",
                (table_id, table_id),
            ).fetchall()
        ]
    for cid in ids:
        if not cid:
            continue
        conn.execute(
            "INSERT OR IGNORE INTO session_characters (session_id, character_id) VALUES (?, ?)",
            (sid, int(cid)),
        )
    return sid


def seat_options_for_player(conn, table, host_uid, player_uid):
    """Every matching-game sheet a host may assign to this player (any account, any table)."""
    tid = table["id"]
    table_game = row_game(table)
    host = is_host_user(conn, host_uid) or is_table_host(conn, tid, host_uid)
    rows = conn.execute(
        """
        SELECT c.id, c.name, c.game, c.char_type, c.owner_id, c.table_id,
               u.username AS owner_username, u.display_name AS owner_display,
               t.name AS seated_table_name
        FROM characters c
        LEFT JOIN users u ON u.id = c.owner_id
        LEFT JOIN play_tables t ON t.id = c.table_id
        WHERE NOT EXISTS (
            SELECT 1 FROM admin_character_hidden h
            WHERE h.host_id = ? AND h.character_id = c.id
        )
        ORDER BY c.name COLLATE NOCASE
        """,
        (host_uid,),
    ).fetchall()
    out = []
    for row in rows:
        if table_game and not same_game(row["game"], table_game):
            continue
        owner = row["owner_id"]
        seated = row["table_id"]
        # Already on this table for this player — nothing to do.
        if owner == player_uid and seated == tid:
            continue
        # Non-hosts may only offer their own / this player's unseated sheets.
        if not host:
            if owner not in (player_uid, host_uid, None):
                continue
            if seated and seated != tid:
                continue
        if owner == player_uid:
            origin = "their library"
            rank = 0
        elif owner == host_uid:
            origin = "your library"
            rank = 1
        elif owner is None:
            origin = "unassigned"
            rank = 2
        else:
            label = person_label(row["owner_username"], row["owner_display"])
            origin = f"{label}'s library"
            rank = 3
        if seated == tid:
            origin = f"{origin} · already at this table"
            rank = rank + 0.5
        elif seated:
            other = row["seated_table_name"] or f"table #{seated}"
            origin = f"{origin} · at {other} — will move"
            rank = rank + 0.25
        out.append(
            {
                "id": row["id"],
                "name": row["name"],
                "game": row["game"],
                "char_type": row["char_type"] or "PC",
                "origin": origin,
                "rank": rank,
            }
        )
    out.sort(key=lambda c: (c["rank"], (c["name"] or "").lower()))
    for item in out:
        item.pop("rank", None)
    return out


def seat_options_for_self(conn, table, player_uid):
    """Matching sheets from this player's own library that are not already seated here."""
    tid = table["id"]
    table_game = row_game(table)
    rows = conn.execute(
        """
        SELECT c.id, c.name, c.game, c.char_type, c.owner_id, c.table_id
        FROM characters c
        WHERE c.owner_id = ?
        ORDER BY c.name COLLATE NOCASE
        """,
        (player_uid,),
    ).fetchall()
    out = []
    for row in rows:
        if table_game and not same_game(row["game"], table_game):
            continue
        seated = row["table_id"]
        if seated == tid:
            continue
        if seated and seated != tid:
            continue
        out.append(
            {
                "id": row["id"],
                "name": row["name"],
                "game": row["game"],
                "char_type": row["char_type"] or "PC",
                "origin": "your library",
            }
        )
    return out


def session_boards(conn, user_id):
    tables = conn.execute(
        """
        SELECT t.*, m.role
        FROM play_tables t
        JOIN play_members m ON m.table_id = t.id
        WHERE m.user_id = ?
        ORDER BY COALESCE(t.archived, 0), t.name
        """,
        (user_id,),
    ).fetchall()
    boards = []
    for table in tables:
        tid = table["id"]
        people = []
        members = conn.execute(
            """
            SELECT u.id AS user_id, u.username, u.display_name, m.role, m.real_name
            FROM play_members m
            JOIN users u ON u.id = m.user_id
            WHERE m.table_id = ?
            ORDER BY CASE WHEN m.role IN ('owner', 'host') THEN 0 ELSE 1 END, u.username
            """,
            (tid,),
        ).fetchall()
        chars = conn.execute(
            """
            SELECT c.*, u.username AS owner_username, u.display_name AS owner_display
            FROM characters c
            LEFT JOIN users u ON u.id = c.owner_id
            WHERE c.table_id = ? OR c.last_table_id = ?
            ORDER BY c.name
            """,
            (tid, tid),
        ).fetchall()
        table_game = row_game(table)
        archived = bool(table["archived"]) if "archived" in table.keys() else False
        char_models = [SheetChar(c) for c in chars]
        if table_game:
            char_models = [c for c in char_models if same_game(c.game, table_game)]
        for member in members:
            if archived:
                owned = [
                    c
                    for c in char_models
                    if c.owner_id == member["user_id"] and (c.table_id == tid or c.last_table_id == tid)
                ]
            else:
                owned = [c for c in char_models if c.owner_id == member["user_id"] and c.table_id == tid]
            is_host = table["role"] in ("owner", "host") or table["created_by"] == user_id
            is_self = member["user_id"] == user_id
            seat_opts = []
            can_seat = False
            seat_self = False
            if not archived:
                if is_host:
                    seat_opts = seat_options_for_player(conn, table, user_id, member["user_id"])
                    can_seat = True
                elif is_self:
                    # Players seat their own matching sheet from the table board.
                    seat_opts = seat_options_for_self(conn, table, user_id)
                    can_seat = True
                    seat_self = True
            people.append(
                {
                    "user_id": member["user_id"],
                    "username": member["username"],
                    "role": member["role"],
                    "real_name": member["real_name"] or "",
                    "display_name": member["display_name"] or "",
                    "label": person_label(
                        member["username"],
                        member["display_name"],
                        member["real_name"],
                    ),
                    "characters": owned,
                    "seat_options": seat_opts,
                    "can_seat": can_seat,
                    "seat_self": seat_self,
                }
            )
        sess_rows = conn.execute(
            "SELECT * FROM sessions WHERE table_id = ? ORDER BY id DESC",
            (tid,),
        ).fetchall()
        logs = [session_view(s, conn) for s in sess_rows]
        camps = [
            R(c)
            for c in conn.execute(
                "SELECT * FROM campaigns WHERE table_id = ? ORDER BY kind, name",
                (tid,),
            ).fetchall()
        ]
        for camp in camps:
            if not getattr(camp, "kind", None):
                camp.kind = "campaign"
        boards.append(
            {
                "id": tid,
                "name": table["name"],
                "role": table["role"],
                "invite": table["invite_code"],
                "game": table_game,
                "archived": archived,
                "is_host": table["role"] in ("owner", "host") or table["created_by"] == user_id,
                "people": people,
                "characters": char_models,
                "sessions": logs,
                "latest": logs[0] if logs else None,
                "campaigns": camps,
            }
        )
    return boards


@app.route("/sessions", methods=["GET", "POST"])
def sessions():
    uid = current_user_id()
    conn = db()
    if request.method == "POST":
        tid = request.form.get("table_id", type=int) or current_table_id()
        if not tid or not is_table_host(conn, tid, uid):
            conn.close()
            flash("Only the host can log or change session notes.")
            return redirect(url_for("sessions"))
        table = conn.execute("SELECT * FROM play_tables WHERE id = ?", (tid,)).fetchone()
        game = row_game(table) or (request.form.get("game") or "").strip()
        if not game:
            conn.close()
            flash("Set this table's game first. One table is one game.")
            return redirect(url_for("sessions", _anchor=f"table-{tid}"))
        campaign_name = request.form.get("campaign_name") or request.form.get("new_campaign_name") or ""
        if campaign_name == "__NEW__":
            campaign_name = request.form.get("new_campaign_name") or ""
        campaign_kind = (request.form.get("campaign_kind") or "campaign").strip().lower()
        campaign_id = resolve_campaign_id(conn, campaign_name, game, campaign_kind, table_id=tid)
        sid = insert_session_log(
            conn,
            tid,
            game,
            request.form.get("recap") or "",
            request.form.get("growth_notes") or "",
            campaign_id=campaign_id,
        )
        conn.commit()
        conn.close()
        return redirect(url_for("sessions", _anchor=f"table-{tid}"))

    boards = session_boards(conn, uid)
    all_sessions = []
    all_chars = []
    all_camps = []
    for board in boards:
        all_sessions.extend(board["sessions"])
        all_chars.extend(board["characters"])
        all_camps.extend(board["campaigns"])
    conn.close()
    return render_template(
        "sessions.html",
        boards=boards,
        campaigns=all_camps,
        chars=all_chars,
        sessions=all_sessions,
    )


@app.route("/tarot")
def tarot_page():
    """Golden Dawn, Thoth, and Traditional tarot — readings and GM influence."""
    conn = db()
    uid = current_user_id()
    tid = current_table_id()
    saved = kult_tarot.list_saved_readings(conn, owner_id=uid, table_id=tid)
    groups = kult_tarot.readings_grouped_by_template(saved)
    conn.close()
    return render_template(
        "tarot.html",
        tarot=kult_tarot.public_payload(),
        tarot_saved_readings=saved,
        tarot_reading_groups=groups,
    )


@app.route("/mothership")
def mothership_companion_page():
    """Mothership Companion hub — Create, Roll, Maps, Ships."""
    conn = db()
    uid = current_user_id()
    recent = conn.execute(
        """
        SELECT id, name, career, char_type FROM characters
        WHERE owner_id = ? AND lower(game) LIKE '%mothership%'
        ORDER BY id DESC LIMIT 12
        """,
        (uid,),
    ).fetchall()
    conn.close()
    ships = mothership_ships.public_lists()
    return render_template(
        "mothership_companion.html",
        recent_chars=[dict(r) for r in recent],
        ship_frames=ships.get("frames") or [],
    )


@app.route("/mothership/roll/check", methods=["POST"])
def mothership_roll_check():
    payload = request.get_json(silent=True) or {}
    try:
        result = mothership_rolls.check(
            label=str(payload.get("label") or "Combat"),
            target=int(payload.get("target") or 40),
            advantage=payload.get("advantage"),
        )
    except Exception as exc:
        return jsonify({"error": str(exc)}), 400
    return jsonify(result)


@app.route("/mothership/roll/dice", methods=["POST"])
def mothership_roll_dice():
    payload = request.get_json(silent=True) or {}
    try:
        result = mothership_rolls.roll_dice(str(payload.get("expr") or "1d100"))
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    return jsonify(result)


@app.route("/mothership/characters/empty", methods=["POST"])
def mothership_empty_character():
    payload = request.get_json(silent=True) or {}
    built = mothership_rolls.empty_character_sheet(
        name=payload.get("name"),
        klass=payload.get("klass") or payload.get("class"),
    )
    # Reuse the shared insert path via a temporary redirect-aware helper.
    conn = db()
    sit = sit_table_id(built["game"])
    owner_id = current_user_id()
    cur = conn.execute(
        """
        INSERT INTO characters (
            name, game, char_type, notes, career, health, stress, sheet, portrait,
            created_at, table_id, owner_id
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            built["name"],
            built["game"],
            built["char_type"],
            built.get("notes") or "",
            built.get("career") or "",
            built.get("health") or "",
            built.get("stress") or "",
            json.dumps(built.get("sheet") or {}),
            None,
            datetime.utcnow().isoformat(),
            sit,
            owner_id,
        ),
    )
    new_id = cur.lastrowid
    claim_character_for_hosts(conn, new_id)
    conn.commit()
    conn.close()
    return jsonify({"id": new_id, "name": built["name"]})


@app.route("/mothership/ships/generate", methods=["POST"])
def mothership_ship_generate():
    payload = request.get_json(silent=True) or {}
    ship = mothership_ships.generate_ship(
        name=payload.get("name"),
        frame_id=payload.get("frame_id"),
        notes=payload.get("notes"),
    )
    conn = db()
    uid = current_user_id()
    tid = current_table_id()
    now = datetime.utcnow().isoformat()
    cur = conn.execute(
        """
        INSERT INTO mothership_ships (
            name, frame, armor, hull_max, hull_current, combat, speed, instinct,
            sheet_json, text, owner_id, table_id, created_at, updated_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            ship["name"],
            ship.get("frame") or "",
            int(ship.get("armor") or 0),
            int(ship.get("hull_max") or 0),
            int(ship.get("hull_current") or 0),
            int(ship.get("combat") or 0),
            int(ship.get("speed") or 0),
            int(ship.get("instinct") or 0),
            json.dumps(ship.get("sheet") or {}),
            ship.get("text") or "",
            uid,
            tid,
            now,
            now,
        ),
    )
    ship_id = cur.lastrowid
    conn.commit()
    conn.close()
    ship["id"] = ship_id
    return jsonify(ship)


@app.route("/mothership/ships/check", methods=["POST"])
def mothership_ship_check():
    payload = request.get_json(silent=True) or {}
    try:
        result = mothership_ships.roll_ship_check(
            stat=str(payload.get("stat") or "Combat"),
            target=int(payload.get("target") or 30),
            advantage=payload.get("advantage"),
        )
    except Exception as exc:
        return jsonify({"error": str(exc)}), 400
    return jsonify(result)


@app.route("/mothership/ships")
def mothership_ships_list():
    conn = db()
    uid = current_user_id()
    rows = conn.execute(
        """
        SELECT id, name, frame, armor, hull_max, hull_current, combat, speed, instinct, updated_at
        FROM mothership_ships WHERE owner_id = ? ORDER BY id DESC LIMIT 50
        """,
        (uid,),
    ).fetchall()
    conn.close()
    return jsonify({"ships": [dict(r) for r in rows]})


@app.route("/mothership/ships/<int:ship_id>")
def mothership_ship_get(ship_id: int):
    conn = db()
    uid = current_user_id()
    row = conn.execute(
        "SELECT * FROM mothership_ships WHERE id = ? AND owner_id = ?",
        (ship_id, uid),
    ).fetchone()
    conn.close()
    if not row:
        return jsonify({"error": "Ship not found."}), 404
    data = dict(row)
    try:
        data["sheet"] = json.loads(data.pop("sheet_json") or "{}")
    except Exception:
        data["sheet"] = {}
    return jsonify({"ship": data})


@app.route("/mothership/ships/<int:ship_id>/delete", methods=["POST"])
def mothership_ship_delete(ship_id: int):
    conn = db()
    uid = current_user_id()
    conn.execute(
        "DELETE FROM mothership_ships WHERE id = ? AND owner_id = ?",
        (ship_id, uid),
    )
    conn.commit()
    conn.close()
    return jsonify({"ok": True})


@app.route("/mothership/maps")
def mothership_maps_list():
    conn = db()
    uid = current_user_id()
    rows = conn.execute(
        """
        SELECT id, name, updated_at FROM mothership_maps
        WHERE owner_id = ? ORDER BY id DESC LIMIT 50
        """,
        (uid,),
    ).fetchall()
    conn.close()
    return jsonify({"maps": [dict(r) for r in rows]})


@app.route("/mothership/maps/<int:map_id>")
def mothership_map_get(map_id: int):
    conn = db()
    uid = current_user_id()
    row = conn.execute(
        "SELECT * FROM mothership_maps WHERE id = ? AND owner_id = ?",
        (map_id, uid),
    ).fetchone()
    conn.close()
    if not row:
        return jsonify({"error": "Map not found."}), 404
    data = dict(row)
    try:
        payload = json.loads(data.pop("data_json") or "{}")
    except Exception:
        payload = {}
    return jsonify(
        {
            "map": {
                "id": data["id"],
                "name": data["name"],
                "data": payload,
                "updated_at": data.get("updated_at"),
            }
        }
    )


@app.route("/mothership/maps/save", methods=["POST"])
def mothership_map_save():
    payload = request.get_json(silent=True) or {}
    name = (payload.get("name") or "Map").strip() or "Map"
    data = payload.get("data") if isinstance(payload.get("data"), dict) else {}
    map_id = payload.get("id")
    conn = db()
    uid = current_user_id()
    tid = current_table_id()
    now = datetime.utcnow().isoformat()
    blob = json.dumps(data)
    if map_id:
        cur = conn.execute(
            """
            UPDATE mothership_maps
            SET name = ?, data_json = ?, updated_at = ?
            WHERE id = ? AND owner_id = ?
            """,
            (name, blob, now, int(map_id), uid),
        )
        if cur.rowcount == 0:
            conn.close()
            return jsonify({"error": "Map not found."}), 404
        saved_id = int(map_id)
    else:
        cur = conn.execute(
            """
            INSERT INTO mothership_maps (name, data_json, owner_id, table_id, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (name, blob, uid, tid, now, now),
        )
        saved_id = cur.lastrowid
    conn.commit()
    conn.close()
    return jsonify({"id": saved_id, "name": name})


@app.route("/mothership/maps/<int:map_id>/delete", methods=["POST"])
def mothership_map_delete(map_id: int):
    conn = db()
    uid = current_user_id()
    conn.execute(
        "DELETE FROM mothership_maps WHERE id = ? AND owner_id = ?",
        (map_id, uid),
    )
    conn.commit()
    conn.close()
    return jsonify({"ok": True})


@app.route("/tarot/draw", methods=["POST"])
def tarot_draw():
    """Shuffle and draw from Golden Dawn, Thoth, or Traditional."""
    payload = request.get_json(silent=True) or {}
    try:
        drawn = kult_tarot.draw(
            payload.get("deck_id") or "",
            payload.get("spread_id") or "five",
            question=payload.get("question") or "",
        )
    except ValueError as err:
        return jsonify({"ok": False, "error": str(err)}), 400
    return jsonify({"ok": True, **drawn})


@app.route("/tarot/prompt", methods=["POST"])
def tarot_prompt():
    """Stamp a draw into a TABLE VOICE GM prompt for the active game."""
    payload = request.get_json(silent=True) or {}
    cards = payload.get("cards") or []
    if not cards:
        return jsonify({"ok": False, "error": "Draw cards first."}), 400
    try:
        pack = kult_tarot.gm_prompt_pack(
            draw_payload={
                "deck_id": payload.get("deck_id") or "",
                "deck_name": payload.get("deck_name") or "",
                "spread_id": payload.get("spread_id") or "five",
                "spread_name": payload.get("spread_name") or "",
                "question": payload.get("question") or "",
                "cards": cards,
                "log_text": payload.get("log_text") or "",
            },
            game=payload.get("game") or "",
            name=payload.get("name") or "",
        )
    except ValueError as err:
        return jsonify({"ok": False, "error": str(err)}), 400
    return jsonify({"ok": True, **pack})


@app.route("/tarot/readings", methods=["GET"])
def list_tarot_readings():
    """JSON list of named readings for this user / table."""
    conn = db()
    uid = current_user_id()
    tid = current_table_id()
    saved = kult_tarot.list_saved_readings(conn, owner_id=uid, table_id=tid)
    groups = kult_tarot.readings_grouped_by_template(saved)
    conn.close()
    return jsonify({"readings": saved, "groups": groups})


@app.route("/tarot/readings", methods=["POST"])
def save_tarot_reading():
    """Name + save the current draw (one / three / five cards) under a deck spread."""
    payload = request.get_json(silent=True) or {}
    if not payload:
        payload = {
            "name": request.form.get("name"),
            "template_id": request.form.get("template_id"),
            "deck_id": request.form.get("deck_id"),
            "spread_id": request.form.get("spread_id"),
            "question": request.form.get("question"),
            "card_ids": request.form.getlist("card_ids"),
            "log_text": request.form.get("log_text"),
        }
    name = (payload.get("name") or "").strip()
    template_id = (payload.get("template_id") or "").strip()
    question = (payload.get("question") or "").strip()
    log_text = (payload.get("log_text") or "").strip()
    raw_cards = payload.get("cards") if isinstance(payload.get("cards"), list) else []
    card_ids = payload.get("card_ids") or raw_cards or []
    if isinstance(card_ids, str):
        try:
            card_ids = json.loads(card_ids)
        except Exception:
            card_ids = [c.strip() for c in card_ids.split(",") if c.strip()]
    ids: list[str] = []
    for item in card_ids:
        if isinstance(item, dict):
            ids.append(str(item.get("id") or "").strip())
        else:
            ids.append(str(item or "").strip())
    ids = [i for i in ids if i]
    if not name:
        return jsonify({"ok": False, "error": "Name the reading before saving."}), 400
    if not ids:
        return jsonify({"ok": False, "error": "Draw cards first."}), 400
    full_cards = [c for c in raw_cards if isinstance(c, dict) and c.get("id")]
    conn = db()
    try:
        saved = kult_tarot.save_reading(
            conn,
            name=name,
            template_id=template_id,
            question=question,
            card_ids=ids,
            cards=full_cards or None,
            log_text=log_text,
            owner_id=current_user_id(),
            table_id=current_table_id(),
            created_at=datetime.utcnow().isoformat(),
            deck_id=(payload.get("deck_id") or "").strip(),
            spread_id=(payload.get("spread_id") or "").strip(),
        )
    except ValueError as err:
        conn.close()
        return jsonify({"ok": False, "error": str(err)}), 400
    groups = kult_tarot.readings_grouped_by_template(
        kult_tarot.list_saved_readings(
            conn, owner_id=current_user_id(), table_id=current_table_id()
        )
    )
    conn.close()
    return jsonify({"ok": True, "reading": saved, "groups": groups})


@app.route("/tarot/readings/<int:reading_id>", methods=["DELETE"])
def delete_tarot_reading(reading_id: int):
    """Delete a named reading owned by the current user (or at their table if host)."""
    conn = db()
    row = kult_tarot.get_saved_reading(conn, reading_id)
    if not row:
        conn.close()
        return jsonify({"ok": False, "error": "Reading not found."}), 404
    uid = current_user_id()
    tid = current_table_id()
    allowed = row.get("owner_id") == uid or (
        tid and row.get("table_id") == tid and is_table_host(conn, tid, uid)
    )
    if not allowed:
        conn.close()
        return jsonify({"ok": False, "error": "Not allowed."}), 403
    conn.execute("DELETE FROM tarot_readings WHERE id = ?", (reading_id,))
    conn.commit()
    groups = kult_tarot.readings_grouped_by_template(
        kult_tarot.list_saved_readings(conn, owner_id=uid, table_id=tid)
    )
    conn.close()
    return jsonify({"ok": True, "groups": groups})


@app.route("/stories")
def stories():
    conn = db()
    uid = current_user_id()
    tid = current_table_id()
    library_rows = []
    seated_rows = []
    if uid:
        library_rows = conn.execute(
            "SELECT * FROM stories WHERE owner_id = ? ORDER BY id DESC",
            (uid,),
        ).fetchall()
    if tid:
        seated_rows = conn.execute(
            "SELECT * FROM stories WHERE table_id = ? ORDER BY id DESC",
            (tid,),
        ).fetchall()
    rows = seated_rows if tid else library_rows
    # Hosts see every account's matching sheets in Stories PC / Party NPC / Rival pickers.
    gotham_chars = story_game_characters(conn, "AND game = 'Gotham RPG'")
    delta_green_chars = story_game_characters(conn, "AND (game LIKE '%delta green%' OR game = 'Delta Green')")
    coc_chars = story_game_characters(
        conn,
        "AND (game LIKE '%call of cthulhu%' OR game LIKE '%cthulhu%' OR game = 'Call of Cthulhu')",
    )
    blade_runner_chars = story_game_characters(conn, "AND (game LIKE '%blade runner%' OR game = 'Blade Runner')")
    dragonbane_chars = story_game_characters(conn, "AND (game LIKE '%dragonbane%' OR game = 'Dragonbane')")
    psycho_killa_chars = story_game_characters(conn, "AND (game LIKE '%psycho%' OR game = 'Psycho-Killa')")
    cthulhu_dreamt_chars = story_game_characters(
        conn,
        "AND (game LIKE '%dreamt%' OR game LIKE '%dreampt%' OR game = 'Cthulhu Dreamt')",
    )
    twilight_sword_chars = story_game_characters(
        conn,
        "AND (game LIKE '%twilight sword%' OR game LIKE '%twilightsword%' OR game = 'Twilight Sword')",
    )
    marvel_chars = story_game_characters(
        conn,
        "AND (lower(game) LIKE '%marvel%' OR game = 'Marvel Multiverse RPG')",
    )
    vaesen_chars = story_game_characters(conn, "AND (game LIKE '%vaesen%' OR game = 'Vaesen')")
    twd_chars = story_game_characters(
        conn,
        "AND (game LIKE '%walking dead%' OR game = 'The Walking Dead')",
    )
    rotld_chars = story_game_characters(
        conn,
        "AND (game LIKE '%living dead%' OR game = 'Return of the Living Dead')",
    )
    miami86_chars = story_game_characters(
        conn,
        "AND (game LIKE '%miami%' OR game = 'Miami 86')",
    )
    kult_chars = story_game_characters(
        conn,
        "AND (game LIKE '%kult%' OR game LIKE '%divinity lost%' OR game = 'Kult: Divinity Lost')",
    )
    alien_chars = story_game_characters(
        conn,
        "AND (game LIKE '%alien%' OR game = 'Alien')",
    )
    yokai_chars = story_game_characters(
        conn,
        "AND (game LIKE '%yōkai%' OR game LIKE '%yokai%' OR game = 'Yōkai')",
    )
    mothership_chars = story_game_characters(
        conn,
        "AND (game LIKE '%mothership%' OR game = 'Mothership')",
    )
    weirdhope_chars = story_game_characters(
        conn,
        "AND (game LIKE '%weirdhope%' OR game LIKE '%eco-mofos%' OR game LIKE '%eco mofos%' "
        "OR game LIKE '%islands of weirdhope%' OR game LIKE '%island of weirdhope%')",
    )
    kult_tarot_groups = kult_tarot.readings_grouped_by_template(
        kult_tarot.list_saved_readings(conn, owner_id=uid, table_id=tid)
    )
    kult_tarot_tmpls = kult_tarot.templates()
    conn.close()
    return render_template(
        "stories.html",
        stories=[R(r) for r in rows],
        library_stories=[R(r) for r in library_rows],
        seated_stories=[R(r) for r in seated_rows],
        marvel_story_lists=marvel_story_lists(),
        marvel_table_characters=[R(c) for c in marvel_chars],
        miami86_story_tables=MIAMI86_STORY_TABLES,
        miami86_travel_lists=miami86_travel_lists(),
        miami86_table_characters=[R(c) for c in miami86_chars],
        gotham_story_lists=gotham_story.public_lists(),
        gotham_table_characters=[R(c) for c in gotham_chars],
        gotham_premade_characters=gotham_premade.public_index(),
        delta_green_story_lists=delta_green_story.public_lists(),
        delta_green_table_characters=[R(c) for c in delta_green_chars],
        coc_story_lists=call_of_cthulhu_story.public_lists(),
        coc_table_characters=[R(c) for c in coc_chars],
        blade_runner_story_lists=blade_runner_story.public_lists(),
        blade_runner_table_characters=[R(c) for c in blade_runner_chars],
        br_rel_who=list(BR_REL_WHO),
        br_rel_like=list(BR_REL_LIKE),
        br_rel_now=list(BR_REL_NOW),
        br_rel_names=list(BR_REL_NAMES),
        br_rebel_rel_who=list(BR_REBEL_REL_WHO),
        br_rebel_rel_like=list(BR_REBEL_REL_LIKE),
        br_rebel_rel_now=list(BR_REBEL_REL_NOW),
        br_rebel_rel_names=list(BR_REBEL_REL_NAMES),
        br_rebel_rel_knows=list(BR_REBEL_REL_KNOWS),
        weirdhope_story_lists=islands_of_weirdhope_story.public_lists(),
        eco_mofos_story_lists=eco_mofos_story.public_lists(),
        weirdhope_table_characters=[R(c) for c in weirdhope_chars],
        dragonbane_story_lists=dragonbane_story.public_lists(),
        dragonbane_table_characters=[R(c) for c in dragonbane_chars],
        arkand_story_lists=arkand_story.public_lists(),
        psycho_killa_story_lists=psycho_killa_story.public_lists(),
        psycho_killa_table_characters=_psycho_killa_roster(psycho_killa_chars),
        cthulhu_dreamt_story_lists=cthulhu_dreamt_story.public_lists(),
        cthulhu_dreamt_table_characters=[R(c) for c in cthulhu_dreamt_chars],
        twilight_sword_story_lists=twilight_sword_story.public_lists(),
        twilight_sword_table_characters=[R(c) for c in twilight_sword_chars],
        vaesen_story_lists=vaesen_story.public_lists(),
        vaesen_pregen_lists=vaesen_pregen_stories.public_lists(),
        vaesen_table_characters=[R(c) for c in vaesen_chars],
        twd_story_lists=walking_dead_story_lists(),
        twd_table_characters=[R(c) for c in twd_chars],
        rotld_story_lists=rotld_story_lists(),
        rotld_table_characters=[R(c) for c in rotld_chars],
        kult_story_lists=kult_story.public_lists(),
        kult_table_characters=[R(c) for c in kult_chars],
        kult_tarot_reading_groups=kult_tarot_groups,
        kult_tarot_templates=kult_tarot_tmpls,
        alien_story_lists=alien_story.public_lists(),
        alien_table_characters=[R(c) for c in alien_chars],
        yokai_story_lists=yokai_story.public_lists(),
        yokai_table_characters=[R(c) for c in yokai_chars],
        mothership_story_lists=mothership_story.public_lists(),
        mothership_table_characters=[R(c) for c in mothership_chars],
        equipment_shop_lists=equipment_shop.public_lists(),
    )


@app.route("/stories/prompts/delta-green-eaters")
def stories_delta_green_eaters_prompt():
    return jsonify(
        {
            "game": "Delta Green",
            "title": "Eaters of Children",
            "text": delta_green_eaters_prompt(),
        }
    )


@app.route("/stories/prompts/marvel-generic-rules")
def stories_marvel_generic_rules_prompt():
    return jsonify(
        {
            "game": "Marvel Multiverse RPG",
            "title": "Generic Rules for GM",
            "text": marvel_generic_rules_prompt(),
        }
    )


@app.route("/stories/prompts/miami-86-rules")
def stories_miami86_rules_prompt():
    return jsonify(
        {
            "game": "Miami 86",
            "title": "Rules for GM",
            "text": miami86_rules_prompt(),
        }
    )


@app.route("/stories/prompts/gotham-rules")
def stories_gotham_rules_prompt():
    return jsonify(
        {
            "game": "Gotham RPG",
            "title": "Rules for GM",
            "text": gotham_rules_prompt(),
        }
    )




def _alien_species_choices_from_form():
    return [
        request.form.get("species_1"),
        request.form.get("species_2"),
        request.form.get("species_3"),
        request.form.get("species_4"),
    ]


def _kult_character_choices_from_form():
    """Up to five Made Character roster picks for Kult Stories main PCs."""
    from generators.story_pcs import character_ids_from_form

    ids = character_ids_from_form(request.form.get)
    # Keep five slots (None-padded) so Kult scenario pregen merge still works.
    while len(ids) < 5:
        ids.append(None)
    return ids[:5]


def _kult_threat_choices_from_form():
    return [
        request.form.get("threat_1"),
        request.form.get("threat_2"),
        request.form.get("threat_3"),
        request.form.get("threat_4"),
    ]


def _kult_archon_choices_from_form():
    return [
        request.form.get("archon_1"),
        request.form.get("archon_2"),
    ]


def _kult_death_angel_choices_from_form():
    return [
        request.form.get("death_angel_1"),
        request.form.get("death_angel_2"),
        request.form.get("death_angel_3"),
        request.form.get("death_angel_4"),
    ]


def _kult_creature_choices_from_form():
    return [
        request.form.get("creature_1"),
        request.form.get("creature_2"),
    ]


def _kult_cult_choices_from_form():
    return [
        request.form.get("kult_cult_1"),
        request.form.get("kult_cult_2"),
    ]
























def _walking_dead_la_horror_choices_from_form():
    return [
        request.form.get("twd_horror_1"),
        request.form.get("twd_horror_2"),
        request.form.get("twd_horror_3"),
        request.form.get("twd_horror_4"),
    ]








@app.route("/stories/<int:id>/delete", methods=["POST"])
def delete_story(id):
    conn = db()
    conn.execute("DELETE FROM stories WHERE id = ? AND owner_id = ?", (id, current_user_id()))
    conn.commit()
    conn.close()
    return redirect(url_for("stories"))


@app.route("/stories/<int:id>/sit", methods=["POST"])
def sit_story(id):
    conn = db()
    tid = current_table_id()
    row = conn.execute(
        "SELECT id FROM stories WHERE id = ? AND owner_id = ?",
        (id, current_user_id()),
    ).fetchone()
    if not tid or not row:
        conn.close()
        abort(404)
    conn.execute("UPDATE stories SET table_id = ? WHERE id = ?", (tid, id))
    conn.commit()
    conn.close()
    return redirect(url_for("stories"))


@app.route("/stories/<int:id>/stand", methods=["POST"])
def stand_story(id):
    conn = db()
    row = conn.execute("SELECT * FROM stories WHERE id = ?", (id,)).fetchone()
    uid = current_user_id()
    tid = current_table_id()
    if not row:
        conn.close()
        abort(404)
    owner = row["owner_id"]
    seated = row["table_id"]
    host = is_table_host(conn, tid, uid)
    if owner != uid and not (host and seated == tid):
        conn.close()
        abort(404)
    conn.execute("UPDATE stories SET table_id = NULL WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("stories"))


@app.route("/stories/generate/marvel-prompt", methods=["POST"])
def generate_marvel_story_prompt():
    conn = db()
    tid = current_table_id()
    built = generate_marvel_story(
        matchup=request.form.get("matchup"),
        play_as=request.form.get("play_as"),
        main_villain=request.form.get("main_villain"),
        sub_villains=request.form.getlist("sub_villains"),
        rival=request.form.get("rival"),
        minions=request.form.getlist("minions"),
        heroes=[request.form.get("hero_1"), request.form.get("hero_2"), request.form.get("hero_3"), request.form.get("hero_4")],
        main_hero=request.form.get("main_hero"),
        supporting_heroes=request.form.getlist("supporting_heroes"),
        villains=[request.form.get("villain_1"), request.form.get("villain_2"), request.form.get("villain_3"), request.form.get("villain_4")],
        main_character=request.form.get("main_character"),
        supporting_characters=request.form.getlist("supporting_characters"),
        characters=[request.form.get("character_1"), request.form.get("character_2"), request.form.get("character_3"), request.form.get("character_4")],
        scenario=request.form.get("scenario") or request.form.get("generic_scenario"),
        street_level_scenario=request.form.get("street_level_scenario"),
        complication_twist=request.form.get("complication_twist"),
        revolutionary_scenario=request.form.get("revolutionary_scenario"),
        revolutionary_twist=request.form.get("revolutionary_twist"),
        human_trafficking_scenario=request.form.get("human_trafficking_scenario"),
        reptilian_alien_scenario=request.form.get("reptilian_alien_scenario"),
        molech_occult_scenario=request.form.get("molech_occult_scenario"),
        corrupt_government_scenario=request.form.get("corrupt_government_scenario"),
        corporate_blackmail_scenario=request.form.get("corporate_blackmail_scenario"),
        modular_elite_target=request.form.get("modular_elite_target"),
        modular_heroic_opposition=request.form.get("modular_heroic_opposition"),
        modular_occult_alien_complication=request.form.get("modular_occult_alien_complication"),
        random_subs=request.form.get("random_subs"),
        random_minions=request.form.get("random_minions"),
        random_heroes=request.form.get("random_heroes"),
        player_ids=request.form.getlist("player_ids"),
        conn=conn,
        table_id=tid,
    )
    finalize_story(built)
    # One complete Gemini paste: Stories choices + cast + rules (no second Generate on cards).
    from generators.marvel_generic_rules import inject_into_story as inject_marvel_rules

    inject_marvel_rules(built)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)
    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            built["game"],
            built["title"],
            built["text"],
            datetime.utcnow().isoformat(),
            current_table_id(),
            current_user_id(),
        ),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))


@app.route("/stories/marvel/saga/<saga_id>")
def marvel_saga_page(saga_id):
    from generators import secret_wars_inverter

    slug = (saga_id or "").strip().lower()
    if slug != "secret-wars":
        flash("That Marvel Multiverse Saga is not available yet.")
        return redirect(url_for("stories"))
    conn = db()
    marvel_chars = story_game_characters(
        conn,
        "AND (lower(game) LIKE '%marvel%' OR game = 'Marvel Multiverse RPG')",
    )
    bw_state = secret_wars_inverter.load_battleworld_state(
        conn,
        owner_id=current_user_id(),
        table_id=current_table_id(),
    )
    conn.close()
    return render_template(
        "marvel_secret_wars.html",
        marvel_secret_wars_lists=marvel_secret_wars.public_lists(),
        secret_wars_inverter=secret_wars_inverter.public_inverter_catalog(bw_state),
        marvel_table_characters=[R(c) for c in marvel_chars],
        equipment_shop_lists=equipment_shop.public_lists(),
    )


@app.route("/stories/marvel/saga/secret-wars/state", methods=["POST"])
def save_marvel_secret_wars_state():
    from generators import secret_wars_inverter

    conn = db()
    try:
        state = secret_wars_inverter.apply_battleworld_form_and_action(
            conn,
            request.form,
            owner_id=current_user_id(),
            table_id=current_table_id(),
        )
    finally:
        conn.close()
    wants_json = (
        request.form.get("as_json") == "1"
        or "application/json" in (request.headers.get("Accept") or "")
    )
    if wants_json:
        return jsonify(
            {
                "ok": True,
                "state": state,
                "inverter": secret_wars_inverter.public_inverter_catalog(state),
            }
        )
    flash(state.get("last_event_log") or "Updated Battleworld Command state.")
    return redirect(url_for("marvel_saga_page", saga_id="secret-wars"))


@app.route("/stories/generate/marvel-secret-wars", methods=["POST"])
def generate_marvel_secret_wars_prompt():
    from generators import secret_wars_inverter

    conn = db()
    tid = current_table_id()
    oid = current_user_id()
    has_bw_fields = any(
        k in request.form
        for k in ("doom_grip_pct", "hero_plot_pct", "domain_doomstadt", "baron_sheriff_strange")
    )
    built = marvel_secret_wars.generate_secret_wars_story(
        campaign_mode=request.form.get("campaign_mode"),
        campaign_alignment=request.form.get("campaign_alignment"),
        villain_sub_mode=request.form.get("villain_sub_mode"),
        doom_power_mode=request.form.get("doom_power_mode"),
        sw_chapter=request.form.get("sw_chapter"),
        matchup=request.form.get("matchup"),
        play_as=request.form.get("play_as"),
        sw_play_as=request.form.get("sw_play_as"),
        main_villain=request.form.get("main_villain"),
        sub_villains=request.form.getlist("sub_villains"),
        rival=request.form.get("rival"),
        minions=request.form.getlist("minions"),
        heroes=[
            request.form.get("hero_1"),
            request.form.get("hero_2"),
            request.form.get("hero_3"),
            request.form.get("hero_4"),
        ],
        main_hero=request.form.get("main_hero"),
        supporting_heroes=request.form.getlist("supporting_heroes"),
        villains=[
            request.form.get("villain_1"),
            request.form.get("villain_2"),
            request.form.get("villain_3"),
            request.form.get("villain_4"),
        ],
        main_character=request.form.get("main_character"),
        supporting_characters=request.form.getlist("supporting_characters"),
        characters=[
            request.form.get("character_1"),
            request.form.get("character_2"),
            request.form.get("character_3"),
            request.form.get("character_4"),
        ],
        sw_main_villain=request.form.get("sw_main_villain"),
        sw_villains_list=[
            request.form.get("sw_villain_1"),
            request.form.get("sw_villain_2"),
            request.form.get("sw_villain_3"),
            request.form.get("sw_villain_4"),
        ],
        sw_main_hero=request.form.get("sw_main_hero"),
        sw_heroes_list=[
            request.form.get("sw_hero_1"),
            request.form.get("sw_hero_2"),
            request.form.get("sw_hero_3"),
            request.form.get("sw_hero_4"),
        ],
        sw_minions_list=[
            request.form.get("sw_minion_1"),
            request.form.get("sw_minion_2"),
            request.form.get("sw_minion_3"),
        ],
        scenario=request.form.get("scenario") or request.form.get("generic_scenario"),
        street_level_scenario=request.form.get("street_level_scenario"),
        complication_twist=request.form.get("complication_twist"),
        revolutionary_scenario=request.form.get("revolutionary_scenario"),
        revolutionary_twist=request.form.get("revolutionary_twist"),
        human_trafficking_scenario=request.form.get("human_trafficking_scenario"),
        reptilian_alien_scenario=request.form.get("reptilian_alien_scenario"),
        molech_occult_scenario=request.form.get("molech_occult_scenario"),
        corrupt_government_scenario=request.form.get("corrupt_government_scenario"),
        corporate_blackmail_scenario=request.form.get("corporate_blackmail_scenario"),
        modular_elite_target=request.form.get("modular_elite_target"),
        modular_heroic_opposition=request.form.get("modular_heroic_opposition"),
        modular_occult_alien_complication=request.form.get("modular_occult_alien_complication"),
        random_subs=request.form.get("random_subs"),
        random_minions=request.form.get("random_minions"),
        random_heroes=request.form.get("random_heroes"),
        player_ids=request.form.getlist("player_ids"),
        conn=conn,
        table_id=tid,
        owner_id=oid,
        battleworld_form=request.form if has_bw_fields else None,
    )
    finalize_story(built)
    from generators.marvel_generic_rules import inject_into_story as inject_marvel_rules

    inject_marvel_rules(built)
    secret_wars_inverter.ensure_top_badge(built)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)
    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            built["game"],
            built["title"],
            built["text"],
            datetime.utcnow().isoformat(),
            tid,
            current_user_id(),
        ),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))


@app.route("/stories/generate/miami-86", methods=["POST"])
def generate_miami86_story_prompt():
    conn = db()
    char_name, char_sheet = story_character_sheet_for_game(
        conn,
        request.form.get("character_id"),
        "miami",
        miami86_roster_block,
    )
    built = generate_miami86_story(
        scenario=request.form.get("scenario") or "",
        state_line_1=request.form.get("state_line_1"),
        state_line_2=request.form.get("state_line_2"),
        state_line_3=request.form.get("state_line_3"),
        overseas=request.form.get("overseas"),
        character_name=char_name,
        character_sheet=char_sheet,
        **{key: request.form.get(key) for key in MIAMI86_STORY_TABLES},
    )
    finalize_story(built)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)
    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            built["game"],
            built["title"],
            built["text"],
            datetime.utcnow().isoformat(),
            current_table_id(),
            current_user_id(),
        ),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))








@app.route("/stories/generate/gotham-story", methods=["POST"])
def generate_gotham_story_prompt():
    conn = db()
    tid = current_table_id()
    built = generate_gotham_story(
        allegiance=request.form.get("allegiance"),
        character_id=request.form.get("character_id"),
        minion_1=request.form.get("minion_1"),
        minion_2=request.form.get("minion_2"),
        minion_3=request.form.get("minion_3"),
        main_antagonist=request.form.get("main_antagonist"),
        antagonist_role=request.form.get("antagonist_role"),
        wild_card=request.form.get("wild_card"),
        surprise_1=request.form.get("surprise_1"),
        surprise_2=request.form.get("surprise_2"),
        surprise_3=request.form.get("surprise_3"),
        scenario_preset=request.form.get("scenario_preset"),
        situation_preset=request.form.get("situation_preset"),
        custom_scenario=request.form.get("custom_scenario"),
        inciting_hook=request.form.get("inciting_hook"),
        complication_twist=request.form.get("complication_twist"),
        anti_bat_scenario=request.form.get("anti_bat_scenario"),
        anti_bat_twist=request.form.get("anti_bat_twist"),
        murderous_villain_scenario=request.form.get("murderous_villain_scenario"),
        murderous_villain_twist=request.form.get("murderous_villain_twist"),
        conn=conn,
        table_id=tid,
    )
    finalize_story(built)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)

    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            built["game"],
            built["title"],
            built["text"],
            datetime.utcnow().isoformat(),
            tid,
            current_user_id(),
        ),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))




@app.route("/stories/generate/delta-green-story", methods=["POST"])
def generate_delta_green_story_prompt():
    conn = db()
    tid = current_table_id()
    built = generate_delta_green_briefing(
        scenario_id=request.form.get("scenario_id"),
        twist_id=request.form.get("twist_id"),
        custom_twist=request.form.get("custom_twist"),
        complication_twist=request.form.get("complication_twist"),
        inciting_hook=request.form.get("inciting_hook"),
        colombia_scenario=request.form.get("colombia_scenario"),
        colombia_twist=request.form.get("colombia_twist"),
        agent_id=(
            request.form.get("character_id_1")
            or request.form.get("character_id")
            or request.form.get("agent_id")
        ),
        conn=conn,
        table_id=tid,
    )
    delta_green_beasts.inject_beasts_into_briefing(built, _delta_green_beast_choices_from_form())
    delta_green_entities.inject_entities_into_briefing(built, _delta_green_entity_choices_from_form())
    delta_green_latin_supernatural.inject_into_briefing(
        built, _delta_green_supernatural_choices_from_form()
    )
    mythos_catalog.inject_into_briefing(
        built,
        _mythos_choices_from_form(),
        game_label="Delta Green",
    )
    finalize_story(built)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)

    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            built["game"],
            built["title"],
            built["text"],
            datetime.utcnow().isoformat(),
            tid,
            current_user_id(),
        ),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))


@app.route("/stories/generate/call-of-cthulhu-story", methods=["POST"])
def generate_coc_story_prompt():
    conn = db()
    tid = current_table_id()
    built = generate_coc_briefing(
        hook_id=request.form.get("hook_id"),
        twist_id=request.form.get("twist_id"),
        era=request.form.get("era"),
        custom_twist=request.form.get("custom_twist"),
        investigator_id=(
            request.form.get("character_id_1")
            or request.form.get("character_id")
            or request.form.get("investigator_id")
        ),
        conn=conn,
        table_id=tid,
        mythos_raw=_mythos_choices_from_form(),
        inciting_hook_1920s=request.form.get("inciting_hook_1920s"),
        complication_twist_1920s=request.form.get("complication_twist_1920s"),
    )
    finalize_story(built)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)

    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            built["game"],
            built["title"],
            built["text"],
            datetime.utcnow().isoformat(),
            tid,
            current_user_id(),
        ),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))



def _form_pick(name: str, default: str | None = None) -> str | None:
    """Read a form field; treat blank / None sentinels as default; keep __RANDOM__ for generators."""
    val = request.form.get(name)
    if val is None:
        return default
    raw = str(val).strip()
    if raw in ("", "__NONE__", "None", "none"):
        return default
    return raw


@app.route("/stories/generate/blade-runner-story", methods=["POST"])
def generate_blade_runner_story_prompt():
    conn = db()
    tid = current_table_id()
    built = generate_blade_runner_story(
        play_mode=_form_pick("play_mode") or "rep_detect",
        origin_val=_form_pick("origin"),
        core_theme_val=_form_pick("core_theme"),
        core_assign_val=_form_pick("core_assign"),
        crime_assign_val=_form_pick("crime_assign"),
        relevance_val=_form_pick("relevance"),
        complication_val=_form_pick("complication"),
        hook_val=_form_pick("hook"),
        location_val=_form_pick("location"),
        starting_location_val=_form_pick("starting_location"),
        home_turf_val=_form_pick("home_turf"),
        hot_zone_val=_form_pick("hot_zone"),
        neutral_zone_val=_form_pick("neutral_zone"),
        rebel_asset_val=_form_pick("rebel_asset"),
        leveraging_assets_val=_form_pick("leveraging_assets"),
        key_figure_val=_form_pick("key_figure"),
        operation_site_val=_form_pick("operation_site"),
        rep_theme_val=_form_pick("rep_theme"),
        rep_mission_val=_form_pick("rep_mission"),
        rep_prompt_val=_form_pick("rep_prompt"),
        rebel_nature_val=_form_pick("rebel_nature"),
        where_we_go_val=_form_pick("where_we_go"),
        who_we_meet_val=_form_pick("who_we_meet"),
        scene_category_val=_form_pick("scene_category"),
        countdown_event_val=_form_pick("countdown_event"),
        location_environment_val=_form_pick("location_environment"),
        location_place_val=_form_pick("location_place"),
        character_sphere_val=_form_pick("character_sphere"),
        character_trait_val=_form_pick("character_trait"),
        custom_scenario=_form_pick("custom_scenario"),
        rel_who=_form_pick("rel_who"),
        rel_like=_form_pick("rel_like"),
        rel_now=_form_pick("rel_now"),
        rel_name=_form_pick("rel_name"),
        rel_knows=_form_pick("rel_knows"),
        character_id=_form_pick("character_id_1") or _form_pick("character_id"),
        conn=conn,
        table_id=tid,
    )
    finalize_story(built)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)

    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            built["game"],
            built["title"],
            built["text"],
            datetime.utcnow().isoformat(),
            tid,
            current_user_id(),
        ),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))


@app.route("/stories/generate/weirdhope-story", methods=["POST"])
def generate_weirdhope_story_prompt():
    conn = db()
    tid = current_table_id()
    world = (request.form.get("world") or "weirdhope").strip().lower()
    if world in ("", "__RANDOM__", "random"):
        world = random.choice(["weirdhope", "eco-mofos"])
    if world in ("eco", "eco-mofos", "eco_mofos", "ecomofos"):
        built = generate_eco_mofos_story(
            mode=request.form.get("mode"),
            pregen_id=request.form.get("pregen_id"),
            character_id=request.form.get("character_id"),
            custom_scenario=request.form.get("custom_scenario"),
            crisis_id=request.form.get("crisis_id"),
            env_id=request.form.get("env_id"),
            feature_id=request.form.get("feature_id"),
            hazard_id=request.form.get("hazard_id"),
            loot_id=request.form.get("loot_id"),
            encounter_id=request.form.get("encounter_id"),
            time_of_day=request.form.get("time_of_day"),
            job_action=request.form.get("job_action"),
            job_subject=request.form.get("job_subject"),
            job_days=request.form.get("job_days"),
            job_creature=request.form.get("job_creature"),
            job_loot=request.form.get("job_loot"),
            job_person=request.form.get("job_person"),
            job_location=request.form.get("job_location"),
            portent_id=request.form.get("portent_id"),
            consequence_id=request.form.get("consequence_id"),
            yes_no_id=request.form.get("yes_no_id"),
            reaction_id=request.form.get("reaction_id"),
            conn=conn,
            table_id=tid,
        )
    else:
        built = generate_islands_of_weirdhope_story(
            mode=request.form.get("mode"),
            pregen_id=request.form.get("pregen_id"),
            focus=request.form.get("focus"),
            hook_id=request.form.get("hook_id"),
            waters=request.form.get("waters"),
            custom_scenario=request.form.get("custom_scenario"),
            character_id=request.form.get("character_id"),
            scheme_id=request.form.get("scheme_id"),
            scheme_stage=request.form.get("scheme_stage"),
            titan_id=request.form.get("titan_id"),
            body_area=request.form.get("body_area"),
            env_id=request.form.get("env_id"),
            feature_id=request.form.get("feature_id"),
            explore_env_id=request.form.get("explore_env_id"),
            explore_feature_id=request.form.get("explore_feature_id"),
            stuff_id=request.form.get("stuff_id"),
            portent_side=request.form.get("portent_side"),
            portent_id=request.form.get("portent_id"),
            situation_id=request.form.get("situation_id"),
            emotion_id=request.form.get("emotion_id"),
            yes_no_id=request.form.get("yes_no_id"),
            consequence_id=request.form.get("consequence_id"),
            job_action=request.form.get("job_action"),
            job_subject=request.form.get("job_subject"),
            job_days=request.form.get("job_days"),
            job_creature=request.form.get("job_creature"),
            job_loot=request.form.get("job_loot"),
            job_person=request.form.get("job_person"),
            job_location=request.form.get("job_location"),
            deals_dip_id=request.form.get("deals_dip_id"),
            quarry_id=request.form.get("quarry_id"),
            tower_id=request.form.get("tower_id"),
            monster_body_id=request.form.get("monster_body_id"),
            job_id=request.form.get("job_id"),
            island_type=request.form.get("island_type"),
            hazard_id=request.form.get("hazard_id"),
            loot_id=request.form.get("loot_id"),
            coastal_terrain_id=request.form.get("coastal_terrain_id"),
            coastal_roll=request.form.get("coastal_roll"),
            land_roll=request.form.get("land_roll"),
            port_id=request.form.get("port_id"),
            inhabited_port_id=request.form.get("inhabited_port_id"),
            port_event_id=request.form.get("port_event_id"),
            reaction_id=request.form.get("reaction_id"),
            hermit_id=request.form.get("hermit_id"),
            encounter_kind=request.form.get("encounter_kind"),
            bestiary_id=request.form.get("bestiary_id"),
            npc_id=request.form.get("npc_id"),
            sea_floor_id=request.form.get("sea_floor_id"),
            sea_depth=request.form.get("sea_depth"),
            encounter_zone=request.form.get("encounter_zone"),
            encounter_roll=request.form.get("encounter_roll"),
            location_id=request.form.get("location_id"),
            location_empty_id=request.form.get("location_empty_id"),
            building_was_id=request.form.get("building_was_id"),
            building_now_id=request.form.get("building_now_id"),
            building_layout_id=request.form.get("building_layout_id"),
            building_empty_id=request.form.get("building_empty_id"),
            conn=conn,
            table_id=tid,
        )
    built["game"] = WEIRDHOPE_ECO_GAME
    finalize_story(built, game=WEIRDHOPE_ECO_GAME)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(
            {
                "game": WEIRDHOPE_ECO_GAME,
                "title": built["title"],
                "text": built.get("gm_prompt") or built.get("text"),
                "brief": built.get("dispatch_brief"),
            }
        )
    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            WEIRDHOPE_ECO_GAME,
            built["title"],
            built.get("gm_prompt") or built.get("text") or "",
            datetime.utcnow().isoformat(),
            tid,
            current_user_id(),
        ),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))




@app.route("/stories/generate/dragonbane-story", methods=["POST"])
def generate_dragonbane_story_prompt():
    conn = db()
    tid = current_table_id()
    built = generate_dragonbane_story(
        adventure_id=request.form.get("adventure_id"),
        faction_id=request.form.get("faction_id"),
        journey_region=request.form.get("journey_region"),
        statuette_piece_override=request.form.get("statuette_piece"),
        include_omen=request.form.get("include_omen") != "0",
        omen_choice=request.form.get("omen_choice"),
        custom_scenario=request.form.get("custom_scenario"),
        character_id=request.form.get("character_id"),
        conn=conn,
        table_id=tid,
        threat_1=request.form.get("threat_1"),
        threat_2=request.form.get("threat_2"),
        threat_3=request.form.get("threat_3"),
        threat_4=request.form.get("threat_4"),
        threat_5=request.form.get("threat_5"),
        adventure_hook_1=request.form.get("adventure_hook_1"),
        adventure_hook_2=request.form.get("adventure_hook_2"),
        adventure_hook_3=request.form.get("adventure_hook_3"),
        inciting_hook=request.form.get("inciting_hook"),
        complication_twist=request.form.get("complication_twist"),
    )
    dragonbane_la_threats.inject_into_story(
        built,
        [request.form.get(f"db_la_threat_{i}") for i in range(1, 5)],
    )
    finalize_story(built, game="Dragonbane")
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(
            {
                "game": "Dragonbane",
                "title": built["title"],
                "text": built["gm_prompt"],
                "adventure_title": built["adventure"]["title"],
                "location": built["adventure"]["location"],
                "threat": built["adventure"]["threat"],
                "threats": built.get("threats") or [],
                "db_la_threats": built.get("db_la_threats") or [],
                "adventure_hooks": [
                    {"id": h.get("id"), "name": h.get("name"), "site": h.get("site")}
                    for h in (built.get("adventure_hooks") or [])
                ],
                "inciting_hook": built.get("inciting_hook"),
                "complication_twist": built.get("complication_twist"),
                "statuette": built["statuette"],
            }
        )

    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            "Dragonbane",
            built["title"],
            built["gm_prompt"],
            datetime.utcnow().isoformat(),
            tid,
            current_user_id(),
        ),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))


@app.route("/stories/generate/dragonbane-arkand-story", methods=["POST"])
def generate_dragonbane_arkand_story_prompt():
    conn = db()
    tid = current_table_id()
    built = generate_arkand_story(
        adventure_id=request.form.get("adventure_id"),
        district_id=request.form.get("district_id"),
        faction_id=request.form.get("faction_id"),
        campaign_id=request.form.get("campaign_id"),
        npc_id=request.form.get("npc_id"),
        rumor_choice=request.form.get("rumor_choice"),
        underworld_passage_id=request.form.get("underworld_passage_id"),
        underworld_event_id=request.form.get("underworld_event_id"),
        custom_scenario=request.form.get("custom_scenario"),
        character_id=request.form.get("character_id"),
        conn=conn,
        table_id=tid,
        arkand_scenario=request.form.get("arkand_scenario"),
        arkand_twist=request.form.get("arkand_twist"),
    )
    dragonbane_la_threats.inject_into_story(
        built,
        [request.form.get(f"db_la_threat_{i}") for i in range(1, 5)],
    )
    finalize_story(built, game="Dragonbane")
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(
            {
                "game": "Dragonbane",
                "setting": "Arkand",
                "title": built["title"],
                "text": built["gm_prompt"],
                "adventure_title": built["adventure"]["title"],
                "district": built["district"]["name"],
                "faction": built["faction"]["name"],
                "npc": built["npc"]["name"],
                "db_la_threats": built.get("db_la_threats") or [],
            }
        )

    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            "Dragonbane",
            built["title"],
            built["gm_prompt"],
            datetime.utcnow().isoformat(),
            tid,
            current_user_id(),
        ),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))




@app.route("/stories/twilight-sword/pregens/<pregen_id>")
def twilight_sword_pregen_page(pregen_id):
    from generators import twilight_sword_pregen as ts_pregen
    from generators import twilight_sword_story as ts_story

    pg = ts_pregen.resolve_story_pregen(pregen_id)
    if not pg:
        flash("That Twilight Sword pregenerated story is not available.")
        return redirect(url_for("stories"))
    conn = db()
    twilight_chars = story_game_characters(
        conn,
        "AND (game LIKE '%twilight sword%' OR game LIKE '%twilightsword%' OR game = 'Twilight Sword')",
    )
    conn.close()
    return render_template(
        "twilight_sword_trials.html",
        pregen=pg,
        twilight_sword_story_lists=ts_story.public_lists(),
        twilight_sword_table_characters=[R(c) for c in twilight_chars],
    )








@app.route("/stories/generate/psycho-killa-story", methods=["POST"])
def generate_psycho_killa_story_prompt():
    conn = db()
    tid = current_table_id()
    built = generate_psycho_killa_story(
        antagonist=request.form.get("antagonist"),
        area=request.form.get("area"),
        weather=request.form.get("weather"),
        living=request.form.get("living"),
        income=request.form.get("income"),
        decade=request.form.get("decade"),
        attractiveness=request.form.get("attractiveness"),
        opening_event=request.form.get("opening_event"),
        event_while=request.form.get("event_while"),
        theme=request.form.get("theme"),
        custom_scenario=request.form.get("custom_scenario"),
        character_id=request.form.get("character_id"),
        conn=conn,
        table_id=tid,
    )
    finalize_story(built)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)
    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (built["game"], built["title"], built["text"], datetime.utcnow().isoformat(), tid, current_user_id()),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))


@app.route("/stories/generate/rotld-story", methods=["POST"])
def generate_rotld_story_prompt():
    conn = db()
    tid = current_table_id()
    built = generate_rotld_story(
        format_kind=request.form.get("format_kind"),
        era=request.form.get("era"),
        location=request.form.get("location"),
        setup=request.form.get("setup"),
        trioxin_twist=request.form.get("trioxin_twist"),
        title_pick=request.form.get("title_pick"),
        objective=request.form.get("objective"),
        complication=request.form.get("complication"),
        urban_elements=[
            request.form.get("urban_element_1"),
            request.form.get("urban_element_2"),
            request.form.get("urban_element_3"),
        ],
        zombie_strategy=request.form.get("zombie_strategy"),
        custom_scenario=request.form.get("custom_scenario") or request.form.get("scenario"),
    )
    finalize_story(built)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)
    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (built["game"], built["title"], built["text"], datetime.utcnow().isoformat(), tid, current_user_id()),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))






@app.route("/stories/generate/cthulhu-dreamt-story", methods=["POST"])
def generate_cthulhu_dreamt_story_prompt():
    conn = db()
    tid = current_table_id()
    built = generate_cthulhu_dreamt_story(
        hook=request.form.get("hook"),
        plot_hook=request.form.get("plot_hook"),
        great_old_one=request.form.get("great_old_one"),
        lesser_mythos_entity=request.form.get("lesser_mythos_entity"),
        alien_species=request.form.get("alien_species"),
        cult=request.form.get("cult"),
        scenario_complication=request.form.get("scenario_complication"),
        region=request.form.get("region"),
        journey_hazard=request.form.get("journey_hazard"),
        trace_event=request.form.get("trace_event"),
        threat=request.form.get("threat"),
        complication=request.form.get("complication"),
        faction=request.form.get("faction"),
        custom_scenario=request.form.get("custom_scenario"),
        character_id=request.form.get("character_id_1") or request.form.get("character_id"),
        conn=conn,
        table_id=tid,
    )
    mythos_catalog.inject_into_briefing(
        built,
        _mythos_choices_from_form(),
        game_label="Cthulhu Dreamt",
    )
    finalize_story(built)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)
    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (built["game"], built["title"], built["text"], datetime.utcnow().isoformat(), tid, current_user_id()),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))




@app.route("/stories/generate/walking-dead-story", methods=["POST"])
def generate_walking_dead_story_prompt():
    conn = db()
    tid = current_table_id()
    char_name = ""
    char_notes = ""
    char_sheet = ""
    cid = request.form.get("character_id") or ""
    if cid and cid not in ("", "__NONE__", "__RANDOM__"):
        try:
            cid_i = int(cid)
        except ValueError:
            cid_i = None
        if cid_i:
            row = character_access_row(conn, cid_i)
            if row and "walking dead" in (row["game"] or "").lower():
                char_name = row["name"] or ""
                char_notes = row["notes"] or ""
                char_sheet = walking_dead_roster_block(
                    name=char_name,
                    sheet=as_sheet(row["sheet"]),
                    notes=char_notes,
                    health=row["health"],
                    stress=row["stress"],
                    career=row["career"],
                    char_type=row["char_type"],
                )

    def opt(key):
        val = request.form.get(key) or ""
        return None if val in ("",) else val

    built = generate_walking_dead_story(
        country=opt("country"),
        town=opt("town"),
        town_2=opt("town_2"),
        haven=opt("haven"),
        group_issue=opt("group_issue"),
        solo_issue=opt("solo_issue"),
        friend=opt("friend"),
        foe=opt("foe"),
        rival=opt("rival"),
        love_interest=opt("love_interest"),
        friend_feature=opt("friend_feature"),
        foe_feature=opt("foe_feature"),
        rival_feature=opt("rival_feature"),
        love_feature=opt("love_feature"),
        friend_trait=opt("friend_trait"),
        foe_trait=opt("foe_trait"),
        rival_trait=opt("rival_trait"),
        love_trait=opt("love_trait"),
        friend_secret=opt("friend_secret"),
        foe_secret=opt("foe_secret"),
        rival_secret=opt("rival_secret"),
        love_secret=opt("love_secret"),
        friend_gear=opt("friend_gear"),
        foe_gear=opt("foe_gear"),
        rival_gear=opt("rival_gear"),
        love_gear=opt("love_gear"),
        scenario=request.form.get("scenario") or "",
        character_name=char_name,
        character_notes=char_notes,
        character_sheet=char_sheet,
    )
    walking_dead_la_horrors.inject_into_story(
        built,
        horror_choices=_walking_dead_la_horror_choices_from_form(),
    )
    finalize_story(built)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)
    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            built["game"],
            built["title"],
            built["text"],
            datetime.utcnow().isoformat(),
            tid,
            current_user_id(),
        ),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))


@app.route("/stories/generate/vaesen-story", methods=["POST"])
def generate_vaesen_story_prompt():
    conn = db()
    tid = current_table_id()
    built = generate_vaesen_story(
        character_id=request.form.get("character_id"),
        country=request.form.get("country"),
        creature=request.form.get("creature"),
        conflict=request.form.get("conflict"),
        society=request.form.get("society"),
        mysterious_place=request.form.get("mysterious_place"),
        important_city=request.form.get("important_city"),
        celebrity=request.form.get("celebrity"),
        parallel_world=request.form.get("parallel_world"),
        london_location=request.form.get("london_location"),
        prague_history=request.form.get("prague_history"),
        prague_district=request.form.get("prague_district"),
        prague_site=request.form.get("prague_site"),
        prague_inhabitant=request.form.get("prague_inhabitant"),
        prague_pressure=request.form.get("prague_pressure"),
        upsala_starting_point=request.form.get("upsala_starting_point"),
        la_starting_point=request.form.get("la_starting_point"),
        la_town_1=request.form.get("la_town_1"),
        la_town_2=request.form.get("la_town_2"),
        la_town_3=request.form.get("la_town_3"),
        eu_starting_point=request.form.get("eu_starting_point"),
        eu_town_1=request.form.get("eu_town_1"),
        eu_town_2=request.form.get("eu_town_2"),
        eu_town_3=request.form.get("eu_town_3"),
        npc_1=request.form.get("npc_1"),
        npc_2=request.form.get("npc_2"),
        npc_3=request.form.get("npc_3"),
        npc_4=request.form.get("npc_4"),
        invitation=request.form.get("invitation"),
        misdeed=request.form.get("misdeed"),
        custom_scenario=request.form.get("custom_scenario"),
        conn=conn,
        table_id=tid,
        inciting_hook=request.form.get("inciting_hook"),
        complication_twist=request.form.get("complication_twist"),
        la_folklore_scenario=request.form.get("la_folklore_scenario"),
        la_folklore_twist=request.form.get("la_folklore_twist"),
    )
    finalize_story(built)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)
    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (built["game"], built["title"], built["text"], datetime.utcnow().isoformat(), tid, current_user_id()),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))


@app.route("/stories/generate/vaesen-pregen", methods=["POST"])
def generate_vaesen_pregen_prompt():
    conn = db()
    tid = current_table_id()
    built = generate_vaesen_pregen_story(
        story_id=request.form.get("story_id"),
        character_id=request.form.get("character_id"),
        custom_scenario=request.form.get("custom_scenario"),
        conn=conn,
        table_id=tid,
    )
    finalize_story(built)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)
    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (built["game"], built["title"], built["text"], datetime.utcnow().isoformat(), tid, current_user_id()),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))


@app.route("/stories/generate/twilight-sword-story", methods=["POST"])
def generate_twilight_sword_story_prompt():
    conn = db()
    tid = current_table_id()
    from generators.story_pcs import character_ids_from_form

    character_ids = character_ids_from_form(request.form.get)
    built = generate_twilight_sword_story(
        character_id=character_ids[0] if character_ids else request.form.get("character_id"),
        character_ids=character_ids,
        region=request.form.get("region"),
        region_site=request.form.get("region_site"),
        landmark_form=request.form.get("landmark_form"),
        landmark_detail=request.form.get("landmark_detail"),
        landmark_rumor=request.form.get("landmark_rumor"),
        landmark_secret=request.form.get("landmark_secret"),
        dweller_kin=request.form.get("dweller_kin"),
        dweller_role=request.form.get("dweller_role"),
        patron=request.form.get("patron"),
        npc=request.form.get("npc"),
        include_kokkoro=request.form.get("include_kokkoro"),
        kokkoro_look_a=request.form.get("kokkoro_look_a"),
        kokkoro_look_b=request.form.get("kokkoro_look_b"),
        kokkoro_name_a=request.form.get("kokkoro_name_a"),
        kokkoro_name_b=request.form.get("kokkoro_name_b"),
        kokkoro_name_c=request.form.get("kokkoro_name_c"),
        kokkoro_quirk=request.form.get("kokkoro_quirk"),
        kokkoro_quest=request.form.get("kokkoro_quest"),
        custom_scenario=request.form.get("custom_scenario"),
        inciting_hook=request.form.get("inciting_hook"),
        complication_twist=request.form.get("complication_twist"),
        foes=request.form.getlist("foe"),
        pregen_id=request.form.get("pregen_id"),
        trial_progress=request.form.get("trial_progress"),
        world_form=request.form,
        conn=conn,
        table_id=tid,
    )
    twilight_sword_monsters.inject_monsters_into_story(
        built,
        minion_choices=_twilight_sword_minion_choices_from_form(),
        boss_choices=_twilight_sword_boss_choices_from_form(),
    )
    twilight_sword_npcs.inject_npcs_into_story(built, _twilight_sword_npc_choices_from_form())
    twilight_sword_beasts.inject_beasts_into_story(built, _twilight_sword_beast_choices_from_form())
    twilight_sword_entities.inject_entities_into_story(built, _twilight_sword_entity_choices_from_form())
    finalize_story(built, conn=conn, table_id=tid)
    # Rivals after Party NPCs so the stamp sits beside companions but stays clearly antagonistic.
    # Made Characters (char:<id>) and starter Champions both stamp as antagonists here.
    twilight_sword_story.inject_rival_into_story(
        built,
        request.form.get("ts_rival"),
        conn=conn,
        table_id=tid,
        saved_loader=lambda cid: character_access_row(conn, cid),
    )
    # Re-stamp Kin/creature appearance after Party NPCs + Rivals + Monster Cards land,
    # so Gemini sees Strix/Pengu/etc. canon and card-only creature looks on every prompt.
    from generators.twilight_sword_kin_lore import stamp_kin_appearance_into_story

    _kokkoro = (request.form.get("include_kokkoro") or "").strip().lower()
    stamp_kin_appearance_into_story(
        built,
        extra_kins=[
            request.form.get("dweller_kin"),
            "Kokkoro" if _kokkoro not in ("", "no", "none", "__none__", "0", "false") else None,
        ],
    )
    # Keep persisted body and Gemini paste field in lockstep after the late stamp.
    if isinstance(built.get("text"), str):
        built["gm_prompt"] = built["text"]
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)
    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (built["game"], built["title"], built["text"], datetime.utcnow().isoformat(), tid, current_user_id()),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))






@app.route("/stories/generate/kult-story", methods=["POST"])
def generate_kult_story_prompt():
    conn = db()
    tid = current_table_id()
    built = generate_kult_story(
        character_choices=_kult_character_choices_from_form(),
        scenario_id=request.form.get("scenario_id"),
        city=request.form.get("city"),
        hook=request.form.get("hook"),
        pressure=request.form.get("pressure"),
        influence=request.form.get("influence"),
        custom_scenario=request.form.get("custom_scenario"),
        threat_choices=_kult_threat_choices_from_form(),
        archon_choices=_kult_archon_choices_from_form(),
        death_angel_choices=_kult_death_angel_choices_from_form(),
        creature_choices=_kult_creature_choices_from_form(),
        cult_choices=_kult_cult_choices_from_form(),
        tarot_reading_id=request.form.get("tarot_reading_id"),
        conn=conn,
        table_id=tid,
        inciting_hook=request.form.get("inciting_hook"),
        complication_twist=request.form.get("complication_twist"),
        colombia_scenario=request.form.get("colombia_scenario"),
        colombia_scenario_101_200=request.form.get("colombia_scenario_101_200"),
        colombia_twist=request.form.get("colombia_twist"),
    )
    finalize_story(built)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)
    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (built["game"], built["title"], built["text"], datetime.utcnow().isoformat(), tid, current_user_id()),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))


@app.route("/stories/generate/alien-story", methods=["POST"])
def generate_alien_story_prompt():
    conn = db()
    tid = current_table_id()
    built = generate_alien_story(
        character_id=request.form.get("character_id"),
        pregen_id=request.form.get("pregen_id"),
        campaign_frame=request.form.get("campaign_frame"),
        employer=request.form.get("employer"),
        job=request.form.get("job"),
        military_mission=request.form.get("military_mission"),
        colonist_mission=request.form.get("colonist_mission"),
        destination=request.form.get("destination"),
        complication=request.form.get("complication"),
        inciting_hook=request.form.get("inciting_hook"),
        complication_twist=request.form.get("complication_twist"),
        species_choices=_alien_species_choices_from_form(),
        government=request.form.get("government"),
        corporation=request.form.get("corporation"),
        system_id=request.form.get("system_id"),
        solo_mission_id=request.form.get("solo_mission_id"),
        custom_scenario=request.form.get("custom_scenario"),
        conn=conn,
        table_id=tid,
    )
    finalize_story(built)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)
    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (built["game"], built["title"], built["text"], datetime.utcnow().isoformat(), tid, current_user_id()),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))


@app.route("/stories/generate/yokai-story", methods=["POST"])
def generate_yokai_story_prompt():
    conn = db()
    tid = current_table_id()
    built = generate_yokai_story(
        character_id=request.form.get("character_id"),
        pregen_id=request.form.get("pregen_id"),
        enemy_1=request.form.get("enemy_1"),
        enemy_2=request.form.get("enemy_2"),
        boss=request.form.get("boss"),
        region=request.form.get("region"),
        landmark=request.form.get("landmark"),
        site=request.form.get("site"),
        custom_scenario=request.form.get("custom_scenario"),
        conn=conn,
        table_id=tid,
    )
    finalize_story(built)
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)
    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (built["game"], built["title"], built["text"], datetime.utcnow().isoformat(), tid, current_user_id()),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))


@app.route("/stories/generate/mothership-story", methods=["POST"])
def generate_mothership_story_prompt():
    conn = db()
    tid = current_table_id()
    built = generate_mothership_story(
        character_id=request.form.get("character_id"),
        pregen_id=request.form.get("pregen_id"),
        role_id=request.form.get("role_id"),
        bounty_hunter_1=request.form.get("bounty_hunter_1"),
        bounty_hunter_2=request.form.get("bounty_hunter_2"),
        bounty_hunter_3=request.form.get("bounty_hunter_3"),
        contact_report_1=request.form.get("contact_report_1"),
        contact_report_2=request.form.get("contact_report_2"),
        contact_report_3=request.form.get("contact_report_3"),
        wages_character_1=request.form.get("wages_character_1"),
        wages_character_2=request.form.get("wages_character_2"),
        wages_character_3=request.form.get("wages_character_3"),
        wages_character_role_1=request.form.get("wages_character_role_1"),
        wages_character_role_2=request.form.get("wages_character_role_2"),
        wages_character_role_3=request.form.get("wages_character_role_3"),
        custom_scenario=request.form.get("custom_scenario"),
        warden_form=request.form,
        conn=conn,
        table_id=tid,
    )
    finalize_story(built, game="Mothership")
    if request.form.get("as_json") == "1":
        conn.close()
        return jsonify(built)
    cur = conn.execute(
        """
        INSERT INTO stories (game, title, body, created_at, table_id, owner_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (built["game"], built["title"], built["text"], datetime.utcnow().isoformat(), tid, current_user_id()),
    )
    sid = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("stories", _anchor=f"story-{sid}"))




def load_member_session(conn, session_id):
    row = conn.execute("SELECT * FROM sessions WHERE id = ?", (session_id,)).fetchone()
    if not row or not is_member(conn, row["table_id"], current_user_id()):
        return None
    return row


def load_host_session(conn, session_id):
    row = conn.execute("SELECT * FROM sessions WHERE id = ?", (session_id,)).fetchone()
    if not row or not is_table_host(conn, row["table_id"], current_user_id()):
        return None
    return row


@app.route("/sessions/<int:id>/campaign", methods=["POST"])
def update_session_campaign(id):
    conn = db()
    row = load_host_session(conn, id)
    if not row:
        conn.close()
        abort(404)
    campaign_name = request.form.get("campaign_name") or request.form.get("new_campaign_name") or ""
    if campaign_name == "__NEW__":
        campaign_name = request.form.get("new_campaign_name") or ""
    campaign_kind = (request.form.get("campaign_kind") or "campaign").strip().lower()
    campaign_id = resolve_campaign_id(conn, campaign_name, row["game"], campaign_kind, table_id=row["table_id"])
    conn.execute(
        "UPDATE sessions SET campaign_id = ? WHERE id = ?",
        (campaign_id, id),
    )
    conn.commit()
    conn.close()
    return redirect(url_for("sessions", _anchor=f"session-{id}"))


@app.route("/sessions/<int:id>/delete", methods=["POST"])
def delete_session(id):
    conn = db()
    sess = load_host_session(conn, id)
    if not sess:
        conn.close()
        abort(404)
    names = {row["filename"] for row in conn.execute("SELECT filename FROM session_images WHERE session_id = ?", (id,)).fetchall()}
    names.update([sess["map_file"], sess["art_file"]])
    for name in names:
        delete_upload(name)
    conn.execute("DELETE FROM session_images WHERE session_id = ?", (id,))
    conn.execute("DELETE FROM session_characters WHERE session_id = ?", (id,))
    conn.execute("DELETE FROM sessions WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("sessions", _anchor=f"table-{sess['table_id']}"))


@app.route("/sessions/<int:id>/images", methods=["POST"])
def add_session_images(id):
    conn = db()
    row = load_host_session(conn, id)
    if not row:
        conn.close()
        abort(404)
    store_session_images(conn, id, request.files.getlist("session_images"), request.form.getlist("session_image_captions"))
    conn.commit()
    conn.close()
    return redirect(url_for("sessions", _anchor=f"table-{row['table_id']}"))


@app.route("/sessions/<int:id>/recap", methods=["POST"])
def update_session_recap(id):
    conn = db()
    row = load_host_session(conn, id)
    if not row:
        conn.close()
        abort(404)
    conn.execute(
        "UPDATE sessions SET recap = ?, growth_notes = ? WHERE id = ?",
        (request.form.get("recap") or "", request.form.get("growth_notes") or row["growth_notes"] or "", id),
    )
    conn.commit()
    conn.close()
    return redirect(url_for("sessions", _anchor=f"table-{row['table_id']}"))


@app.route("/sessions/images/<int:image_id>/caption", methods=["POST"])
def update_image_caption(image_id):
    caption = request.form.get("caption") or ""
    conn = db()
    link = conn.execute(
        """
        SELECT s.table_id FROM session_images i
        JOIN sessions s ON s.id = i.session_id
        WHERE i.id = ?
        """,
        (image_id,),
    ).fetchone()
    if not link or not is_table_host(conn, link["table_id"], current_user_id()):
        conn.close()
        abort(403)
    conn.execute("UPDATE session_images SET caption = ? WHERE id = ?", (caption, image_id))
    conn.commit()
    conn.close()
    if request.form.get("as_json") == "1":
        return jsonify({"ok": True, "caption": caption})
    return redirect(url_for("sessions", _anchor=f"table-{link['table_id']}"))


@app.route("/sessions/images/<int:image_id>/delete", methods=["POST"])
def delete_session_image(image_id):
    conn = db()
    row = conn.execute(
        """
        SELECT i.filename, s.table_id
        FROM session_images i
        JOIN sessions s ON s.id = i.session_id
        WHERE i.id = ?
        """,
        (image_id,),
    ).fetchone()
    if not row or not is_table_host(conn, row["table_id"], current_user_id()):
        conn.close()
        abort(403)
    delete_upload(row["filename"])
    conn.execute("DELETE FROM session_images WHERE id = ?", (image_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("sessions", _anchor=f"table-{row['table_id']}"))


@app.route("/sessions/<int:id>/caption", methods=["POST"])
def update_caption(id):
    image_type = request.form.get("image_type")
    caption = request.form.get("caption") or ""
    conn = db()
    row = load_host_session(conn, id)
    if not row:
        conn.close()
        abort(404)
    if image_type == "map":
        conn.execute("UPDATE sessions SET map_caption = ? WHERE id = ?", (caption, id))
    elif image_type == "art":
        conn.execute("UPDATE sessions SET art_caption = ? WHERE id = ?", (caption, id))
    conn.commit()
    conn.close()
    return redirect(url_for("sessions", _anchor=f"table-{row['table_id']}"))


@app.route("/media", methods=["GET", "POST"])
def media():
    """Account-wide Media Locker for every game — not locked to an open table."""
    uid = current_user_id()
    if not uid:
        return redirect(url_for("login", next=request.path))
    conn = db()
    # One-time claim: table-era links without an owner go to this account when
    # the user is (or was) the table host, or when the row has no table.
    try:
        conn.execute(
            """
            UPDATE media SET owner_id = ?
            WHERE owner_id IS NULL
              AND (
                table_id IS NULL
                OR table_id IN (
                    SELECT id FROM play_tables WHERE created_by = ?
                )
                OR table_id IN (
                    SELECT table_id FROM play_members
                    WHERE user_id = ? AND role IN ('owner', 'host')
                )
              )
            """,
            (uid, uid, uid),
        )
        conn.commit()
    except sqlite3.OperationalError:
        pass
    if request.method == "POST":
        game = request.form.get("game") or request.form.get("new_game_name") or ""
        if game == "__NEW__":
            game = request.form.get("new_game_name") or ""
        title = (request.form.get("title") or "").strip()
        url = safe_media_url(request.form.get("url") or "")
        media_type = request.form.get("media_type") or "Content"
        if game and title and url:
            conn.execute(
                "INSERT INTO media (game, media_type, title, url, owner_id, table_id) "
                "VALUES (?, ?, ?, ?, ?, NULL)",
                (game.strip(), media_type, title, url, uid),
            )
            conn.commit()
        elif game and title and not url:
            flash("Media links must be http:// or https:// URLs.")
        conn.close()
        return redirect(url_for("media"))
    items = [
        R(m)
        for m in conn.execute(
            """
            SELECT * FROM media
            WHERE owner_id = ?
               OR (
                    owner_id IS NULL
                    AND table_id IN (
                        SELECT table_id FROM play_members WHERE user_id = ?
                    )
               )
            ORDER BY game, media_type, title
            """,
            (uid, uid),
        ).fetchall()
    ]
    conn.close()
    return render_template("media.html", media_items=items)


@app.route("/media/<int:id>/delete", methods=["POST"])
def delete_media(id):
    uid = current_user_id()
    if not uid:
        return redirect(url_for("login", next=request.path))
    conn = db()
    row = conn.execute("SELECT * FROM media WHERE id = ?", (id,)).fetchone()
    if not row:
        conn.close()
        return redirect(url_for("media"))
    keys = row.keys()
    owner = row["owner_id"] if "owner_id" in keys else None
    tid = row["table_id"] if "table_id" in keys else None
    allowed = owner == uid
    if not allowed and tid and is_table_host(conn, tid, uid):
        allowed = True
    if allowed:
        conn.execute("DELETE FROM media WHERE id = ?", (id,))
        conn.commit()
    else:
        flash("You can only delete media links you own.")
    conn.close()
    return redirect(url_for("media"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if session.get("user_id"):
        return redirect(url_for("home"))
    error = ""
    # Seed CSRF for the registration form.
    csrf_token()
    needs_invite = False
    conn = db()
    try:
        user_count = conn.execute("SELECT COUNT(*) AS n FROM users").fetchone()["n"]
        needs_invite = int(user_count or 0) > 0
    finally:
        conn.close()
    if request.method == "POST":
        username = (request.form.get("username") or "").strip()
        password = request.form.get("password") or ""
        confirm = request.form.get("confirm") or ""
        display_name = (request.form.get("display_name") or "").strip()
        invite_code = (request.form.get("invite_code") or "").strip().upper().replace(" ", "")
        if not USERNAME_RE.match(username):
            error = "Username must be 3–24 letters, numbers, or underscores."
        elif len(password) < 8:
            error = "Password must be at least 8 characters."
        elif password != confirm:
            error = "Passwords do not match."
        else:
            conn = db()
            exists = conn.execute(
                "SELECT id FROM users WHERE lower(username) = lower(?)",
                (username,),
            ).fetchone()
            if exists:
                conn.close()
                error = "That username is taken."
            else:
                user_count = conn.execute("SELECT COUNT(*) AS n FROM users").fetchone()["n"]
                join_table = None
                if int(user_count or 0) > 0:
                    if not invite_code:
                        conn.close()
                        error = "After the first account, registration needs a table invite code from the host."
                        return render_template("register.html", error=error, needs_invite=True)
                    join_table = conn.execute(
                        "SELECT * FROM play_tables WHERE invite_code = ?",
                        (invite_code,),
                    ).fetchone()
                    if not join_table:
                        conn.close()
                        error = "That invite code was not found. Ask the host for a current Table invite."
                        return render_template("register.html", error=error, needs_invite=True)
                conn.execute(
                    "INSERT INTO users (username, password_hash, created_at, display_name) VALUES (?, ?, ?, ?)",
                    (username, generate_password_hash(password), datetime.utcnow().isoformat(), display_name),
                )
                conn.commit()
                user = conn.execute(
                    "SELECT * FROM users WHERE lower(username) = lower(?)",
                    (username,),
                ).fetchone()
                if join_table and user:
                    conn.execute(
                        "INSERT OR IGNORE INTO play_members (table_id, user_id, role) VALUES (?, ?, 'player')",
                        (join_table["id"], user["id"]),
                    )
                    conn.commit()
                conn.close()
                _establish_login(
                    user["id"],
                    remember=True,
                    username=user["username"],
                    display_name=(user["display_name"] if "display_name" in user.keys() else "") or "",
                )
                if join_table:
                    session["table_id"] = join_table["id"]
                    flash(f"Account created and joined {join_table['name']}.")
                else:
                    flash("Account created. Characters and stories stay on this account.")
                return redirect(url_for("home"))
    return render_template("register.html", error=error, needs_invite=needs_invite)


@app.route("/login", methods=["GET", "POST"])
def login():
    csrf_token()
    nxt = _safe_local_next(
        request.args.get("next") or request.form.get("next"),
        url_for("home"),
    )
    signed_in = getattr(g, "user", None)
    if not signed_in:
        sid = session.get("user_id")
        if sid:
            conn = db()
            signed_in = load_user(conn, sid)
            conn.close()
    error = ""
    notice = ""
    if request.method == "POST":
        username = (request.form.get("username") or "").strip()
        password = request.form.get("password") or ""
        conn = db()
        user = conn.execute(
            "SELECT * FROM users WHERE lower(username) = lower(?)",
            (username,),
        ).fetchone()
        conn.close()
        if not user:
            if username.lower() == "admin":
                error = (
                    "No account named Admin on this server yet. "
                    "Admin library is a host feature after you sign in — it is not a built-in login. "
                    "Create an account on Register (username Admin is fine), or sign in with the username "
                    "you registered on this site. Fly and your PC keep separate accounts."
                )
            else:
                error = (
                    "Unknown username. Register that name on this site first. "
                    "Fly and your PC keep separate accounts — a login that works on your computer "
                    "is not copied here automatically. Sign out first if you are switching accounts."
                )
        elif not password_matches(user["password_hash"], password):
            error = (
                "Wrong password for that username. "
                "On this computer use Forgot password below. "
                "On a remote host, sign in if you can and use Table → Change password."
            )
        else:
            # Stay signed in when the checkbox is checked (cookie lasts ~180 days).
            # Unchecked → browser-session cookie only (clears when the browser closes).
            remember = request.form.get("remember") == "1"
            _establish_login(
                user["id"],
                remember=remember,
                username=user["username"],
                display_name=(user["display_name"] if "display_name" in user.keys() else "") or "",
            )
            return redirect(nxt)
    return render_template(
        "login.html",
        error=error,
        notice=notice,
        next=nxt,
        signed_in=signed_in,
        local_reset=local_password_reset_allowed(),
        token_reset=False,
    )


@app.route("/login/reset", methods=["POST"])
def login_reset():
    """Forgot-password recovery — desktop opt-in only; never on hosted proxies."""
    if not local_password_reset_allowed():
        abort(403)
    username = (request.form.get("username") or "").strip()
    password = request.form.get("password") or ""
    confirm = request.form.get("confirm") or ""
    nxt = _safe_local_next(request.form.get("next"), url_for("home"))
    error = ""
    if not USERNAME_RE.match(username):
        error = "Username must be 3–24 letters, numbers, or underscores."
    elif len(password) < 8:
        error = "New password must be at least 8 characters."
    elif password != confirm:
        error = "Passwords do not match."
    else:
        conn = db()
        user = conn.execute(
            "SELECT * FROM users WHERE lower(username) = lower(?)",
            (username,),
        ).fetchone()
        if not user:
            conn.close()
            error = (
                "That username is not on this server. "
                "Register it first, or check spelling. Fly and your PC keep separate accounts."
            )
        else:
            conn.execute(
                "UPDATE users SET password_hash = ? WHERE id = ?",
                (generate_password_hash(password), user["id"]),
            )
            conn.commit()
            conn.close()
            _establish_login(
                user["id"],
                remember=True,
                username=user["username"],
                display_name=(user["display_name"] if "display_name" in user.keys() else "") or "",
            )
            flash("Password updated. You are signed in.")
            return redirect(nxt)
    signed_in = None
    sid = session.get("user_id")
    if sid:
        conn = db()
        signed_in = load_user(conn, sid)
        conn.close()
    return render_template(
        "login.html",
        error=error,
        notice="",
        next=nxt,
        signed_in=signed_in,
        local_reset=True,
        token_reset=False,
    )


@app.route("/account/password", methods=["POST"])
def account_password():
    uid = current_user_id()
    current = request.form.get("current_password") or ""
    password = request.form.get("password") or ""
    confirm = request.form.get("confirm") or ""
    conn = db()
    user = load_user(conn, uid)
    if not user:
        conn.close()
        return redirect(url_for("login"))
    if not password_matches(user["password_hash"], current):
        conn.close()
        flash("Current password did not match.")
        return redirect(url_for("tables"))
    if len(password) < 8:
        conn.close()
        flash("New password must be at least 8 characters.")
        return redirect(url_for("tables"))
    if password != confirm:
        conn.close()
        flash("New passwords do not match.")
        return redirect(url_for("tables"))
    conn.execute(
        "UPDATE users SET password_hash = ? WHERE id = ?",
        (generate_password_hash(password), uid),
    )
    conn.commit()
    conn.close()
    flash("Password changed.")
    return redirect(url_for("tables"))


@app.route("/logout", methods=["POST", "GET"])
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/tables", methods=["GET"])
def tables():
    conn = db()
    uid = current_user_id()
    mine = [R(r) for r in user_tables(conn, uid)]
    members = []
    invite = ""
    if current_table_id():
        members = [
            R(r)
            for r in conn.execute(
                """
                SELECT u.username, m.role
                FROM play_members m
                JOIN users u ON u.id = m.user_id
                WHERE m.table_id = ?
                ORDER BY u.username
                """,
                (current_table_id(),),
            ).fetchall()
        ]
        row = conn.execute(
            "SELECT invite_code FROM play_tables WHERE id = ?",
            (current_table_id(),),
        ).fetchone()
        invite = row["invite_code"] if row else ""
    conn.close()
    return render_template("tables.html", tables=mine, members=members, invite=invite)


def apply_table_game(conn, table_id, game):
    game = (game or "").strip()
    if game == "__NEW__":
        game = (request.form.get("new_game_name") or "").strip()
    if not game:
        return ""
    conn.execute("UPDATE play_tables SET game = ? WHERE id = ?", (game, table_id))
    seated = conn.execute("SELECT id, game FROM characters WHERE table_id = ?", (table_id,)).fetchall()
    for ch in seated:
        if not same_game(ch["game"], game):
            conn.execute("UPDATE characters SET table_id = NULL WHERE id = ?", (ch["id"],))
    return game


@app.route("/tables/create", methods=["POST"])
def table_create():
    name = (request.form.get("name") or "").strip() or "New table"
    game = (request.form.get("game") or "").strip()
    if game == "__NEW__":
        game = (request.form.get("new_game_name") or "").strip()
    if game:
        game = canonical_game_name(game)
    if not game:
        flash("Pick the game this table is for. One table is one game.")
        return redirect(url_for("tables"))
    uid = current_user_id()
    conn = db()
    code = new_invite_code()
    while conn.execute("SELECT 1 FROM play_tables WHERE invite_code = ?", (code,)).fetchone():
        code = new_invite_code()
    cur = conn.execute(
        "INSERT INTO play_tables (name, invite_code, created_by, created_at, game) VALUES (?, ?, ?, ?, ?)",
        (name, code, uid, datetime.utcnow().isoformat(), game),
    )
    tid = cur.lastrowid
    conn.execute(
        "INSERT INTO play_members (table_id, user_id, role) VALUES (?, ?, 'owner')",
        (tid, uid),
    )
    orphan = conn.execute("SELECT COUNT(*) AS n FROM play_tables").fetchone()["n"]
    if orphan == 1:
        claim_orphan_rows(conn, tid, uid)
    conn.commit()
    conn.close()
    session["table_id"] = tid
    flash(f"Table opened for {game}. Share the invite code so players can bring that game's characters.")
    return redirect(url_for("tables"))


@app.route("/tables/<int:table_id>/game", methods=["POST"])
def table_set_game(table_id):
    uid = current_user_id()
    conn = db()
    if not is_table_host(conn, table_id, uid):
        conn.close()
        abort(403)
    game = apply_table_game(conn, table_id, request.form.get("game") or "")
    conn.commit()
    conn.close()
    if not game:
        flash("Pick a game. One table is one game.")
    else:
        flash(f"This table is {game}. Characters from other games were sent back to their libraries.")
    return redirect(_safe_local_next(request.form.get("next"), url_for("sessions", _anchor=f"table-{table_id}")))


@app.route("/tables/join", methods=["POST"])
def table_join():
    code = (request.form.get("invite_code") or "").strip().upper().replace(" ", "")
    uid = current_user_id()
    conn = db()
    table = conn.execute("SELECT * FROM play_tables WHERE invite_code = ?", (code,)).fetchone()
    if not table:
        conn.close()
        flash("That invite code was not found.")
        return redirect(url_for("tables"))
    if not is_member(conn, table["id"], uid):
        conn.execute(
            "INSERT INTO play_members (table_id, user_id, role) VALUES (?, ?, 'player')",
            (table["id"], uid),
        )
        conn.commit()
    conn.close()
    session["table_id"] = table["id"]
    table_game = row_game(table)
    if table_game:
        flash(
            f"Joined {table['name']} ({table_game}). On Characters, Bring to table any {table_game} "
            "sheet you already made, or create/generate a new one — it seats here and the host can manage it."
        )
    else:
        flash(f"Joined {table['name']}. On Characters, bring a character to this table or create one.")
    return redirect(url_for("characters"))


@app.route("/tables/switch", methods=["POST"])
def table_switch():
    tid = request.form.get("table_id", type=int)
    conn = db()
    ok = is_member(conn, tid, current_user_id())
    conn.close()
    if not ok:
        abort(403)
    session["table_id"] = tid
    return redirect(url_for("characters"))


@app.route("/tables/pause", methods=["POST"])
def table_pause():
    session.pop("table_id", None)
    flash("Back to your library. Seated characters stay at that table until someone removes them.")
    return redirect(url_for("characters"))


@app.route("/tables/leave", methods=["POST"])
def table_leave():
    tid = request.form.get("table_id", type=int) or current_table_id()
    uid = current_user_id()
    conn = db()
    role = member_role(conn, tid, uid)
    if not role:
        conn.close()
        abort(404)
    if role in ("owner", "host"):
        conn.close()
        flash("Hosts close a table instead of leaving it. That keeps player accounts intact.")
        return redirect(url_for("tables"))
    unseat_user_at_table(conn, tid, uid)
    conn.execute(
        "DELETE FROM play_members WHERE table_id = ? AND user_id = ?",
        (tid, uid),
    )
    conn.commit()
    conn.close()
    if session.get("table_id") == tid:
        session.pop("table_id", None)
    flash("You left the table. Your characters and stories are still on your account.")
    return redirect(url_for("tables"))


@app.route("/tables/delete", methods=["POST"])
def table_delete():
    tid = request.form.get("table_id", type=int)
    uid = current_user_id()
    conn = db()
    if not is_table_host(conn, tid, uid):
        conn.close()
        abort(403)
    archive_play_table(conn, tid)
    conn.commit()
    conn.close()
    if session.get("table_id") == tid:
        session.pop("table_id", None)
    flash("Run ended. Session logs stay on Sessions. Player characters stay in your admin library.")
    return redirect(url_for("sessions"))


@app.route("/tables/reopen", methods=["POST"])
def table_reopen():
    tid = request.form.get("table_id", type=int)
    uid = current_user_id()
    conn = db()
    if not is_member(conn, tid, uid):
        conn.close()
        abort(403)
    if is_table_host(conn, tid, uid):
        conn.execute("UPDATE play_tables SET archived = 0, archived_at = NULL WHERE id = ?", (tid,))
        conn.commit()
    conn.close()
    session["table_id"] = tid
    return redirect(url_for("sessions", _anchor=f"table-{tid}"))


@app.route("/tables/<int:table_id>/seat-player", methods=["POST"])
def table_seat_player(table_id):
    uid = current_user_id()
    conn = db()
    table = conn.execute("SELECT * FROM play_tables WHERE id = ?", (table_id,)).fetchone()
    archived = bool(table["archived"]) if table and "archived" in table.keys() else False
    if not table or archived:
        conn.close()
        abort(404)
    host = is_table_host(conn, table_id, uid)
    player_id = request.form.get("user_id", type=int)
    char_id = request.form.get("character_id", type=int)
    nxt = url_for("sessions", _anchor=f"table-{table_id}")
    # Hosts seat anyone at the table; players seat only themselves.
    if not host:
        if not is_member(conn, table_id, uid) or player_id != uid:
            conn.close()
            abort(403)
    if not player_id or not char_id or not is_member(conn, table_id, player_id):
        conn.close()
        flash("Pick a player at this table and a character to seat.")
        return redirect(nxt)
    row = conn.execute("SELECT * FROM characters WHERE id = ?", (char_id,)).fetchone()
    if not row:
        conn.close()
        flash("That character is gone.")
        return redirect(nxt)
    if host:
        # Hosts may seat sheets they manage, own, or may claim from players at their tables.
        if not (
            host_can_manage_character(conn, row, uid)
            or host_can_claim_character(conn, row, uid)
            or row["owner_id"] in (player_id, uid, None)
        ):
            conn.close()
            flash("You can only seat that player's sheet, one of yours, or another account sheet from Admin.")
            return redirect(nxt)
    else:
        # Players may only bring their own sheet to their own seat.
        if row["owner_id"] != uid or player_id != uid:
            conn.close()
            flash("You can only seat your own character at this table.")
            return redirect(nxt)
    table_game = row_game(table)
    if table_game and not same_game(row["game"], table_game):
        conn.close()
        flash(f"This table is {table_game}. {row['name']} is {row['game']}.")
        return redirect(nxt)
    seated = row["table_id"]
    # Hosts may move a sheet from another table onto this one; players may not.
    if seated and seated != table_id and not host:
        conn.close()
        flash(f"{row['name']} is seated at another table.")
        return redirect(nxt)
    admin_unhide_character(conn, table["created_by"], char_id)
    if host:
        conn.execute(
            "UPDATE characters SET table_id = ?, host_id = ?, last_table_id = ?, owner_id = ? WHERE id = ?",
            (table_id, table["created_by"], table_id, player_id, char_id),
        )
        flash(f"Seated {row['name']} for that player.")
    else:
        conn.execute(
            "UPDATE characters SET table_id = ?, host_id = ?, last_table_id = ? WHERE id = ?",
            (table_id, table["created_by"], table_id, char_id),
        )
        flash(f"Seated {row['name']} at this table.")
    conn.commit()
    conn.close()
    return redirect(nxt)


@app.route("/tables/<int:table_id>/member-name", methods=["POST"])
def table_member_name(table_id):
    uid = current_user_id()
    conn = db()
    if not is_table_host(conn, table_id, uid):
        conn.close()
        abort(403)
    user_id = request.form.get("user_id", type=int)
    real_name = (request.form.get("real_name") or "").strip()
    if user_id and is_member(conn, table_id, user_id):
        conn.execute(
            "UPDATE play_members SET real_name = ? WHERE table_id = ? AND user_id = ?",
            (real_name, table_id, user_id),
        )
        conn.commit()
    conn.close()
    return redirect(url_for("sessions", _anchor=f"table-{table_id}"))


@app.route("/tables/<int:table_id>/last", methods=["POST"])
def table_last_recap(table_id):
    uid = current_user_id()
    conn = db()
    if not is_table_host(conn, table_id, uid):
        conn.close()
        flash("Only the host can change session notes.")
        return redirect(url_for("sessions", _anchor=f"table-{table_id}"))
    recap = request.form.get("recap") or ""
    growth = request.form.get("growth_notes") or ""
    table = conn.execute("SELECT * FROM play_tables WHERE id = ?", (table_id,)).fetchone()
    game = row_game(table) or "Session"
    latest = conn.execute(
        "SELECT * FROM sessions WHERE table_id = ? ORDER BY id DESC LIMIT 1",
        (table_id,),
    ).fetchone()
    files = request.files.getlist("session_images")
    captions = request.form.getlist("session_image_captions")
    if latest:
        conn.execute(
            "UPDATE sessions SET recap = ?, growth_notes = ? WHERE id = ?",
            (recap, growth or latest["growth_notes"] or "", latest["id"]),
        )
        store_session_images(conn, latest["id"], files, captions)
        sid = latest["id"]
    else:
        sid = insert_session_log(conn, table_id, game, recap, growth)
    conn.commit()
    conn.close()
    return redirect(url_for("sessions", _anchor=f"table-{table_id}"))


def ensure_core_tables():
    """Minimum schema so a blank Fly volume can boot even if init_db fails mid-migration."""
    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    conn = sqlite3.connect(str(DB_PATH))
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS characters (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            game TEXT NOT NULL,
            char_type TEXT NOT NULL DEFAULT 'PC',
            notes TEXT DEFAULT '',
            career TEXT DEFAULT '',
            health TEXT DEFAULT '',
            stress TEXT DEFAULT '',
            sheet TEXT DEFAULT '{}',
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS play_tables (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            invite_code TEXT NOT NULL UNIQUE,
            created_by INTEGER NOT NULL,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS play_members (
            table_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            role TEXT NOT NULL DEFAULT 'player',
            PRIMARY KEY (table_id, user_id)
        );
        """
    )
    conn.commit()
    conn.close()


def boot_db():
    ensure_core_tables()
    try:
        init_db()
    except Exception as err:
        print("init_db failed, core tables already in place:", err, flush=True)


def run_server():
    """Serve on 0.0.0.0. Prefer gunicorn; Werkzeug's dev server resets keep-alive
    sockets, which the Cursor preview reports as ERR_EMPTY_RESPONSE."""
    _ensure_runtime_storage()
    port = int(os.environ.get("PORT", "43147"))
    bind = f"[::]:{port}"
    try:
        from gunicorn.app.base import BaseApplication
    except ImportError:
        app.run(host="0.0.0.0", port=port, debug=False, use_reloader=False, threaded=True)
        return

    class _GunicornApp(BaseApplication):
        def __init__(self, application, options):
            self.options = options
            self.application = application
            super().__init__()

        def load_config(self):
            for key, value in self.options.items():
                self.cfg.set(key, value)

        def load(self):
            return self.application

    _GunicornApp(
        app,
        {
            "bind": bind,
            "workers": 1,
            "threads": 8,
            "timeout": 120,
            "keepalive": 5,
            "accesslog": "-",
            "errorlog": "-",
        },
    ).run()


if __name__ == "__main__":
    run_server()

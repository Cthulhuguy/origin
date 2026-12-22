# Blade Alien

Dedicated table-ledger for **Alien RPG** and **Blade Runner RPG** only.

This is a new app extracted from Origin `last-minute-plans-vamos-rodriguez/quest-keeper`
(the source of https://table-ledger.fly.dev/). It is not a change to table-ledger itself.

## Run locally

```bash
cd blade-alien
python3 -m pip install -r requirements.txt
python3 app.py
```

Default port is **43147** (`PORT` env overrides). Open http://127.0.0.1:43147/

Sign in or create an account, then pick Alien or Blade Runner on Home.

## What is included

- Home chooser between Alien and Blade Runner
- Same signed-in tabs as table-ledger: Home, Characters, Stories, Sessions, Media Locker, Table, Tutorial, plus host Admin library
- Alien and Blade Runner character generators, story generators, sheets, themes, and backgrounds
- Shared ledger features those two games use (tables, CSRF, media locker, GM prompts)
- Tarot tab with Golden Dawn, Thoth, and Traditional decks; named readings stamp into Alien and Blade Runner GM prompts as TABLE VOICE influence

## Gaps vs the live site

- Other ledger games are omitted (stubs keep the shared Flask app booting)
- Official PDFs are not hosted in-app; rules/tables live in the generators the same way table-ledger does. User-uploaded books stay in each account's Media Locker after you add them
- Database is local SQLite under `data/` (or `TABLE_LEDGER_DATA`)

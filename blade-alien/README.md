# Blade Alien

Dedicated table-ledger for **Alien RPG**, **Blade Runner RPG**, and **Kult: Divinity Lost**.

This is a new app extracted from Origin `last-minute-plans-vamos-rodriguez/quest-keeper`
(the source of https://table-ledger.fly.dev/). It is not a change to table-ledger itself.

## Run locally

```bash
cd blade-alien
python3 -m pip install -r requirements.txt
python3 app.py
```

Default port is **43147** (`PORT` env overrides). Open http://127.0.0.1:43147/

Sign in or create an account, then pick Alien, Blade Runner, or Kult: Divinity Lost on Home.

## What is included

- Home chooser between Alien, Blade Runner, and Kult: Divinity Lost
- Same signed-in tabs as table-ledger: Home, Characters, Stories, Sessions, Media Locker, Table, Tutorial, plus host Admin library
- Alien, Blade Runner, and Kult character generators, story generators, sheets, themes, and backgrounds
- Kult sheet: attributes, advantages and disadvantages, dark secrets, relations, wounds, stability, gear, and notes
- Shared ledger features those games use (tables, CSRF, media locker, GM prompts)
- Tarot tab with Golden Dawn, Thoth, and Traditional decks; named readings stamp into GM prompts as TABLE VOICE influence

## Gaps vs the live site

- The live Kult Tarot page is the official 68-card deck. This app’s Tarot tab stays the Golden Dawn, Thoth, and Traditional decks; a saved reading from that tab can still be locked into a Kult story
- Other ledger games are omitted (stubs keep the shared Flask app booting)
- Official PDFs are not hosted in-app; rules/tables live in the generators the same way table-ledger does. User-uploaded books stay in each account's Media Locker after you add them
- Database is local SQLite under `data/` (or `TABLE_LEDGER_DATA`)

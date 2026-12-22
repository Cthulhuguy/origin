"""GM prompts address Claude, not Gemini (except Alien corp / tarot zodiac)."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("TABLE_LEDGER_DATA", tempfile.mkdtemp(prefix="blade-alien-claude-"))
os.environ.setdefault("TABLE_LEDGER_UPLOADS", os.environ["TABLE_LEDGER_DATA"] + "/uploads")
os.environ.setdefault("SECRET_KEY", "unit-test-secret-key")
os.environ.setdefault("SESSION_COOKIE_SECURE", "0")
sys.path.insert(0, str(ROOT))

from generators.alien_story import generate_alien_story  # noqa: E402
from generators.blade_runner_story import generate_blade_runner_story  # noqa: E402
from generators.gm_voice import table_voice_for  # noqa: E402


def _gm_gemini_mentions(text: str) -> list[str]:
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        if "Gemini" not in line and "GEMINI" not in line:
            continue
        if "Gemini Exoplanet" in line:
            continue
        hits.append(f"{i}: {line.strip()}")
    return hits


class GmClaudeTests(unittest.TestCase):
    def test_table_voice_names_claude(self):
        voice = table_voice_for("Alien")
        self.assertIn("You (Claude)", voice)
        self.assertNotIn("You (Gemini)", voice)

    def test_alien_story_gm_is_claude(self):
        built = generate_alien_story()
        text = built["text"]
        self.assertIn("You are Claude, Game Mother", text)
        self.assertEqual(_gm_gemini_mentions(text), [])

    def test_blade_runner_story_gm_is_claude(self):
        lapd = generate_blade_runner_story(play_mode="rep_detect")
        rebel = generate_blade_runner_story(play_mode="replicant_rebellion")
        for built in (lapd, rebel):
            text = built["text"]
            self.assertIn("You are Claude, Game Master (Esper)", text)
            self.assertEqual(_gm_gemini_mentions(text), [])
            self.assertIn("Claude is the Esper / Game Runner", text)


if __name__ == "__main__":
    unittest.main()

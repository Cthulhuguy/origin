"""Login must survive a missing users row and Cursor-hosted identity."""

from __future__ import annotations

import hashlib
import hmac
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
TMP = tempfile.mkdtemp(prefix="blade-alien-login-")
os.environ["TABLE_LEDGER_DATA"] = TMP
os.environ["TABLE_LEDGER_UPLOADS"] = str(Path(TMP) / "uploads")
os.environ["SECRET_KEY"] = "unit-test-secret-key"
os.environ["SESSION_COOKIE_SECURE"] = "0"
os.environ.pop("CURSOR_APP_ID", None)
sys.path.insert(0, str(ROOT))

from app import (  # noqa: E402
    _secret_key,
    _username_from_identity,
    _want_secure_cookies,
    app,
    db,
)


def _csrf(html: str) -> str:
    m = re.search(r'name="_csrf"\s+value="([^"]+)"', html)
    assert m, "csrf field missing"
    return m.group(1)


class SecretKeyTests(unittest.TestCase):
    def test_hmac_fallback_is_stable(self):
        with patch.dict(os.environ, {"SECRET_KEY": "", "CURSOR_APP_ID": "app_xyz"}, clear=False):
            with patch("app.Path.is_file", return_value=False):
                a = _secret_key()
                b = _secret_key()
        self.assertEqual(a, b)
        self.assertEqual(
            a,
            hmac.new(b"blade-alien-session-v1", b"app_xyz", hashlib.sha256).hexdigest(),
        )

    def test_secure_cookies_on_cursor_app_id(self):
        with patch.dict(os.environ, {"SESSION_COOKIE_SECURE": "", "CURSOR_APP_ID": "app_1"}, clear=False):
            self.assertTrue(_want_secure_cookies())

    def test_username_from_identity(self):
        self.assertEqual(
            _username_from_identity({"email": "ada@example.com", "name": "Ada Lovelace", "sub": "user:1"}),
            "ada",
        )
        self.assertTrue(_username_from_identity({"sub": "user:99"}).startswith("player_"))


class FlaskLoginTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        app.config["SESSION_COOKIE_SECURE"] = False
        self.client = app.test_client()

    def test_register_then_home_stays_signed_in(self):
        conn = db()
        try:
            conn.execute("DELETE FROM play_members")
            conn.execute("DELETE FROM users")
            conn.commit()
        except Exception:
            conn.rollback()
        finally:
            conn.close()
        html = self.client.get("/register").get_data(as_text=True)
        csrf = _csrf(html)
        resp = self.client.post(
            "/register",
            data={
                "_csrf": csrf,
                "username": "persist_user",
                "password": "longenough",
                "confirm": "longenough",
                "display_name": "Persist",
            },
            follow_redirects=True,
        )
        body = resp.get_data(as_text=True)
        self.assertEqual(resp.status_code, 200)
        self.assertIn("persist_user", body)
        home = self.client.get("/").get_data(as_text=True)
        self.assertIn("persist_user", home)
        self.assertIn("Sign out", home)

    def test_identity_signs_in_without_cookie(self):
        ident = {
            "sub": "user:4242",
            "email": "viewer@example.com",
            "name": "Cursor Viewer",
            "kind": "person",
        }
        with patch("app.cursor_identity.read_identity", return_value=ident):
            fresh = app.test_client()
            page = fresh.get("/characters")
            body = page.get_data(as_text=True)
            self.assertEqual(page.status_code, 200)
            self.assertNotIn("Sign in</h2>", body)
            self.assertTrue("viewer" in body or "Cursor Viewer" in body)
            conn = db()
            row = conn.execute(
                "SELECT * FROM users WHERE cursor_sub = ?",
                ("user:4242",),
            ).fetchone()
            conn.close()
            self.assertIsNotNone(row)
            conn = db()
            conn.execute("DELETE FROM users WHERE cursor_sub = ?", ("user:4242",))
            conn.commit()
            conn.close()
            again = fresh.get("/")
            again_body = again.get_data(as_text=True)
            self.assertEqual(again.status_code, 200)
            self.assertIn("Sign out", again_body)
            conn = db()
            restored = conn.execute(
                "SELECT * FROM users WHERE cursor_sub = ?",
                ("user:4242",),
            ).fetchone()
            conn.close()
            self.assertIsNotNone(restored)

    def test_generate_alien_stays_signed_in(self):
        ident = {
            "sub": "user:generate",
            "email": "gen@example.com",
            "name": "Gen Viewer",
            "kind": "person",
        }
        with patch("app.cursor_identity.read_identity", return_value=ident):
            c = app.test_client()
            page = c.get("/characters")
            html = page.get_data(as_text=True)
            self.assertEqual(page.status_code, 200)
            self.assertLess(len(page.data), 1_200_000)
            self.assertNotIn("CALL OF CTHULHU generator", html)
            csrf = _csrf(html)
            resp = c.post(
                "/characters/generate/alien",
                data={
                    "_csrf": csrf,
                    "char_type": "PC",
                    "pregen_id": "__NONE__",
                    "career": "__RANDOM__",
                    "method": "random",
                    "skill_mode": "random",
                },
                follow_redirects=True,
            )
            body = resp.get_data(as_text=True)
            self.assertEqual(resp.status_code, 200)
            self.assertIn("Sign out", body)
            self.assertNotIn("Sign in</h2>", body)
            self.assertIn("Character Sheet", body)
            self.assertNotIn("That page hit an error", body)

    def _generate_follow(self, client, path, extra):
        page = client.get("/characters")
        html = page.get_data(as_text=True)
        self.assertEqual(page.status_code, 200)
        data = {"_csrf": _csrf(html), "char_type": "PC"}
        data.update(extra)
        resp = client.post(path, data=data, follow_redirects=True)
        body = resp.get_data(as_text=True)
        self.assertEqual(resp.status_code, 200)
        self.assertIn("Sign out", body)
        self.assertNotIn("Sign in</h2>", body)
        self.assertNotIn("That page hit an error", body)
        self.assertIn("Character Sheet", body)
        return body

    def test_generate_blade_runner_lapd_opens_sheet(self):
        ident = {
            "sub": "user:br-lapd",
            "email": "brlapd@example.com",
            "name": "BR LAPD",
            "kind": "person",
        }
        with patch("app.cursor_identity.read_identity", return_value=ident):
            body = self._generate_follow(
                app.test_client(),
                "/characters/generate/blade-runner",
                {
                    "creator_mode": "lapd",
                    "nature": "__RANDOM__",
                    "archetype": "__RANDOM__",
                    "years": "__RANDOM__",
                    "attr_mode": "random",
                    "skill_mode": "random",
                },
            )
            self.assertIn("Nature", body)

    def test_generate_blade_runner_rebel_opens_sheet(self):
        ident = {
            "sub": "user:br-rebel",
            "email": "brrebel@example.com",
            "name": "BR Rebel",
            "kind": "person",
        }
        with patch("app.cursor_identity.read_identity", return_value=ident):
            self._generate_follow(
                app.test_client(),
                "/characters/generate/blade-runner",
                {
                    "creator_mode": "replicant_rebellion",
                    "origin": "__RANDOM__",
                    "archetype": "__RANDOM__",
                },
            )


if __name__ == "__main__":
    unittest.main()

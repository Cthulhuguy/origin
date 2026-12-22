"""Read the Grok Build / Cursor private-app viewer from request headers.

Does not throw. Never logs the token. Used so Flask login survives the
host's ephemeral SQLite: each request carries a fresh identity JWT.
"""

from __future__ import annotations

import os
from typing import Any, Optional

_jwks_client = None


def _header(headers, name: str) -> str:
    if headers is None:
        return ""
    try:
        get = headers.get
    except Exception:
        return ""
    for key in (name, name.lower(), name.upper(), name.title()):
        try:
            val = get(key)
        except Exception:
            val = None
        if val:
            return str(val).strip()
    return ""


def read_identity(headers) -> Optional[dict[str, Any]]:
    """Return a verified viewer dict, or None if this is not a Cursor-hosted request."""
    app_id = (os.environ.get("CURSOR_APP_ID") or "").strip()
    issuer = (os.environ.get("CURSOR_APP_IDENTITY_ISSUER") or "").strip().rstrip("/")
    if not app_id or not issuer:
        return None
    token = _header(headers, "x-cursor-identity-v2") or _header(headers, "x-cursor-identity")
    if not token:
        return None
    try:
        import jwt
        from jwt import PyJWKClient
    except Exception:
        return None
    global _jwks_client
    try:
        if _jwks_client is None:
            keys_url = f"{issuer}/keys"
            try:
                _jwks_client = PyJWKClient(keys_url, cache_keys=True, timeout=8, lifespan=3600)
            except TypeError:
                _jwks_client = PyJWKClient(keys_url)
        signing_key = _jwks_client.get_signing_key_from_jwt(token)
        claims = jwt.decode(
            token,
            signing_key.key,
            algorithms=["RS256"],
            audience=app_id,
            issuer=issuer,
            options={"require": ["sub", "exp"]},
        )
    except Exception:
        return None
    sub = str(claims.get("sub") or "").strip()
    if not sub:
        return None
    email = str(claims.get("email") or "").strip()
    name = str(claims.get("name") or "").strip()
    return {
        "sub": sub,
        "email": email,
        "name": name,
        "kind": str(claims.get("kind") or "person"),
    }

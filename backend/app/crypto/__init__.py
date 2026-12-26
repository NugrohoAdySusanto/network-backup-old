"""Plaintext pass-through stubs for network-backup-old (baseline without encryption)."""
from __future__ import annotations

import hmac
import json
from typing import Any


def constant_time_equal(a: str | bytes, b: str | bytes) -> bool:
    return hmac.compare_digest(a, b)


def derive_key_aes128_gcm(*_args: Any, **_kwargs: Any) -> bytes:
    return b""


def encrypt_secret(value: str, *_args: Any, **_kwargs: Any) -> str:
    return value


def decrypt_secret(value: str, *_args: Any, **_kwargs: Any) -> str:
    return value


def create_repo_manifest(_master_password: str = "", repo_id: str = "", *_args: Any, **_kwargs: Any) -> bytes:
    payload = {
        "repo_id": str(repo_id),
        "dek": None,
        "version": 0,
        "plaintext_mode": True,
    }
    return json.dumps(payload).encode("utf-8")


def verify_and_read_repo_manifest(data: bytes, *_args: Any, **_kwargs: Any) -> dict[str, Any]:
    if data:
        try:
            parsed = json.loads(data.decode("utf-8"))
            if isinstance(parsed, dict):
                parsed.setdefault("dek", None)
                parsed.setdefault("version", 0)
                parsed.setdefault("plaintext_mode", True)
                return parsed
        except (UnicodeDecodeError, json.JSONDecodeError):
            pass
    return {"dek": None, "version": 0, "plaintext_mode": True}


def encrypt_payload_aes128(data: bytes, *_args: Any, **_kwargs: Any) -> bytes:
    return data


def decrypt_payload_aes128(data: bytes, *_args: Any, **_kwargs: Any) -> bytes:
    return data


__all__ = [
    "constant_time_equal",
    "derive_key_aes128_gcm",
    "encrypt_secret",
    "decrypt_secret",
    "create_repo_manifest",
    "verify_and_read_repo_manifest",
    "encrypt_payload_aes128",
    "decrypt_payload_aes128",
]

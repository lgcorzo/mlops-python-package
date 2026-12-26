"""Deterministic canonical JSON SHA-256 checksum utilities."""

import hashlib
import hmac
import json
from typing import Any


def sha256_canonical_json(payload: dict[str, Any]) -> str:
    """Return a deterministic lowercase hex SHA-256 digest for a JSON-serializable dict."""
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def verify_canonical_checksum(payload: dict[str, Any], expected_hex: str) -> bool:
    """Verify a payload's canonical JSON SHA-256 digest in constant time.

    Args:
        payload: JSON-serializable dictionary to hash and verify.
        expected_hex: Expected hexadecimal SHA-256 digest (case-insensitive).

    Returns:
        True if the computed digest matches ``expected_hex``, False otherwise.
    """
    return hmac.compare_digest(sha256_canonical_json(payload), expected_hex.lower())

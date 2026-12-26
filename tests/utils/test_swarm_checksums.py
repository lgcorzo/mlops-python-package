"""Unit tests for swarm_checksums."""

from regression_model_template.utils.swarm_checksums import (
    sha256_canonical_json,
    verify_canonical_checksum,
)


def test_sha256_canonical_json_is_key_order_independent() -> None:
    """Key ordering must not change the resulting SHA-256 digest."""
    d1 = sha256_canonical_json({"b": 2, "a": {"y": 1, "x": 0}})
    d2 = sha256_canonical_json({"a": {"x": 0, "y": 1}, "b": 2})
    assert d1 == d2
    assert len(d1) == 64


def test_verify_canonical_checksum_valid_digest() -> None:
    """Verification succeeds when payload matches the expected hex digest."""
    payload = {"a": 1, "b": {"x": 0, "y": 2}}
    digest = sha256_canonical_json(payload)
    assert verify_canonical_checksum(payload, digest) is True


def test_verify_canonical_checksum_uppercase_hex_digest() -> None:
    """Verification succeeds when the expected hex digest is uppercase."""
    payload = {"a": 1, "b": {"x": 0, "y": 2}}
    digest = sha256_canonical_json(payload).upper()
    assert verify_canonical_checksum(payload, digest) is True


def test_verify_canonical_checksum_wrong_digest() -> None:
    """Verification fails when the expected digest does not match."""
    payload = {"a": 1, "b": {"x": 0, "y": 2}}
    wrong_digest = "0" * 64
    assert verify_canonical_checksum(payload, wrong_digest) is False


def test_verify_canonical_checksum_mutated_payload() -> None:
    """Verification fails when the payload is mutated after computing the digest."""
    payload = {"a": 1, "b": {"x": 0, "y": 2}}
    digest = sha256_canonical_json(payload)
    mutated_payload = {"a": 1, "b": {"x": 0, "y": 3}}
    assert verify_canonical_checksum(mutated_payload, digest) is False

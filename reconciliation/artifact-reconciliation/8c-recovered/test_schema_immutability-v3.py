"""
Subsystem 8 — Advisory Intelligence Layer
Schema immutability lock (CI ENFORCED)

These schemas define the acceptance boundary for advisory artifacts.
They must not drift without an explicit, reviewable update.

We pin the raw schema resource bytes to blake3 hashes.
Any change (even whitespace) breaks CI until the pinned hashes are updated intentionally.
"""

from __future__ import annotations

from blake3 import blake3
import importlib.resources as resources

from aletheia_forensis.advisory.load import (
    load_advisory_packet_schema_v1,
    load_retrieval_set_schema_v1,
)

# NOTE: Populate these once by running this test, observing the failure output,
# and pasting in the printed "actual" hashes. After that, any schema drift is a hard fail.
_PINNED = {
    "AdvisoryPacketSchema_1.json": "3f7bcda84400e429b6cd4afb77c9d430fbddfd0d94f8976aac0cf642dc305737",
    "RetrievalSetSchema_1.json": "bcfca96d97208ac70243ed1723c4579a9f3721c95129a8bb5e883412da48ff6a",
}


def _read_schema_bytes(filename: str) -> bytes:
    pkg = resources.files("aletheia_forensis.advisory.schemas")
    p = pkg.joinpath(filename)
    return p.read_bytes()


def _b3_hex(data: bytes) -> str:
    return blake3(data).hexdigest()


def test_schema_resource_bytes_are_immutable():
    # Ensure loader still works (dialect/$id/check_schema enforcement stays in place)
    a = load_advisory_packet_schema_v1()
    r = load_retrieval_set_schema_v1()
    assert isinstance(a, dict)
    assert isinstance(r, dict)

    for filename, pinned in _PINNED.items():
        raw = _read_schema_bytes(filename)

        # Must be valid UTF-8 (schemas are text resources)
        raw.decode("utf-8")

        actual = _b3_hex(raw)
        assert pinned != "PIN_ME", (
            f"Schema pin not set for {filename}. "
            f"Set _PINNED[{filename!r}] = {actual!r}"
        )

        assert actual == pinned, (
            f"Schema drift detected for {filename}: "
            f"expected {pinned!r}, got {actual!r}"
        )

"""
Subsystem 8 — Advisory Intelligence Layer
Schema loader (authoritative, package-relative).

No callers should hardcode filesystem paths to schemas.
"""

from __future__ import annotations

import json
from typing import Dict, Any
import importlib.resources as resources


def load_advisory_packet_schema_v1() -> Dict[str, Any]:
    return _load_schema_json("AdvisoryPacketSchema_1.json")


def load_retrieval_set_schema_v1() -> Dict[str, Any]:
    return _load_schema_json("RetrievalSetSchema_1.json")


def _load_schema_json(filename: str) -> Dict[str, Any]:
    """
    Load a schema JSON from src/aletheia_forensis/advisory/schemas/.

    Uses package resources so it works the same in:
    - editable installs
    - wheels
    - tests
    """
    try:
        schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
        schema_path = schema_pkg.joinpath(filename)
        data = schema_path.read_text(encoding="utf-8")
        return json.loads(data)
    except Exception as exc:
        raise RuntimeError(
            f"Failed to load advisory schema resource: {filename}"
        ) from exc

# Historical standalone artifact — src/aletheia_forensis/tests/test_quality_snapshot_runner.py

Conversation: 3c (697e7b6a-19f8-832c-98bd-f9167d918d59)
Raw JSON message ID: a80e2bc7-e91c-4476-a3e2-6575a124a0e0
Payload ordinal: 24
Original path: src/aletheia_forensis/tests/test_quality_snapshot_runner.py

Versioned historical candidate. Not executed in the current repository and not declared current canonical implementation.

from __future__ import annotations

from pathlib import Path
import types

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot


def test_run_quality_snapshot_calls_build_and_persist(tmp_path: Path, monkeypatch):
    root = tmp_path / "evidence_store"

    calls = {"build": [], "persist": []}

    def fake_build_quality_object(*, policy_snapshot, evidence_object):
        calls["build"].append((policy_snapshot, evidence_object))
        # Return a stub object with an ID-like attribute expected by persistence
        return types.SimpleNamespace(quality_object_id=f"blake3:{evidence_object}", to_canonical_json=lambda: "{}")

    def fake_persist_quality_object(*, root_evidence_dir, quality_object):
        calls["persist"].append((root_evidence_dir, quality_object.quality_object_id))
        p = root_evidence_dir / "objects" / "blake3" / f"{quality_object.quality_object_id}.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("{}", encoding="utf-8")
        return p

    monkeypatch.setattr(
        "aletheia_forensis.quality.build.build_quality_object",
        fake_build_quality_object,
        raising=True,
    )
    monkeypatch.setattr(
        "aletheia_forensis.quality.persist.persist_quality_object",
        fake_persist_quality_object,
        raising=True,
    )

    policy = object()
    evidence = ["a" * 64, "b" * 64]

    out = run_quality_snapshot(
        root_evidence_dir=root,
        policy_snapshot=policy,
        evidence_objects=evidence,
    )

    assert len(out) == 2
    assert len(calls["build"]) == 2
    assert len(calls["persist"]) == 2
    assert out[0].exists() and out[1].exists()

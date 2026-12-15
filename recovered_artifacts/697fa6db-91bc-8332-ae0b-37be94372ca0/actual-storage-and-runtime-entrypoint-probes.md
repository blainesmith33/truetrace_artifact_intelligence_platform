# Actual source search and termination-only runner source

Historical source recovery, 2026-12-15. Raw: `TrueTrace/Aletheia Forensis d_ The Reel Forensics Engine – Project Index_697fa6db-91bc-8332-ae0b-37be94372ca0.raw.json` (blob `03f598ed8994894de3a531d2b7e97daf8bfe9cff`); Markdown blob `f4dd97efb0ecb8457d8e2ee8e9fc963dab4068c6`. Historical evidence only, not new authorization or runtime certification.

## Source user message `a699e063-5884-457c-a695-fb5122d6fbf1`

(deck@steamdeck aletheia-forensis)$ rg -n --hidden --no-ignore-vcs -S "artifact|persist|store|evidence_store|output_dir|write_" src/aletheia_forensis
src/aletheia_forensis/policy/snapshot_store.py
12:from aletheia_forensis.storage.atomic import atomic_write_bytes
50:def persist_policy_snapshot(
119:        atomic_write_bytes(out_path, record_bytes)

src/aletheia_forensis/dev_smoke.py
7:from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
8:from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
10:from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
11:from aletheia_forensis.evidence.gap import EvidenceGap, persist_evidence_gap_immutable
17:    root_evidence_dir = project_root / "evidence_store"
25:    policy_rec = persist_policy_snapshot(
42:    snap1 = persist_evidence_snapshot(
48:    snap2 = persist_evidence_snapshot(
56:    # 3) EvidenceObject (header-only, immutable persistence)
65:    p1 = persist_evidence_object_immutable(evidence_store_root=root_evidence_dir, obj=ev_obj)
66:    p2 = persist_evidence_object_immutable(evidence_store_root=root_evidence_dir, obj=ev_obj)
69:    # 4) EvidenceGap (HALT_STRUCTURAL, immutable persistence)
75:    g1 = persist_evidence_gap_immutable(evidence_store_root=root_evidence_dir, gap=gap)
76:    g2 = persist_evidence_gap_immutable(evidence_store_root=root_evidence_dir, gap=gap)

src/aletheia_forensis/quality/persist.py
11:class QualityPersistenceError(RuntimeError):
12:    """Base error for quality persistence failures."""
15:class QualityPersistenceSchemaError(QualityPersistenceError):
19:class QualityPersistenceDeterminismError(QualityPersistenceError):
23:class QualityPersistenceCollisionError(QualityPersistenceError):
29:    Canonical JSON bytes for persistence.
45:            raise QualityPersistenceSchemaError("to_canonical_json() must return str")
57:            raise QualityPersistenceSchemaError("Cannot serialize object to JSON")
78:    raise QualityPersistenceDeterminismError(
88:    If not, persistence still proceeds and enforces determinism + write-once semantics.
101:def persist_quality_object(*, root_evidence_dir: Path, quality_object: Any) -> Path:
103:    Write-once / idempotent persistence for QualityObject artifacts.
118:        raise QualityPersistenceSchemaError(str(e)) from e
122:        raise QualityPersistenceSchemaError("QualityObject missing quality_object_id")
127:        raise QualityPersistenceDeterminismError(
142:        raise QualityPersistenceCollisionError(

src/aletheia_forensis/schema/schemas/cut_descriptor.schema.json
121:          "artifact_locator": { "type": "object" }

src/aletheia_forensis/schema/schemas/identity_object.schema.json
33:      "description": "Stable content-addressed identifier for this IdentityObject instance (decision artifact)."
127:          "artifact_locator": {
181:          "description": "Record schema versions for all referenced artifacts.",

src/aletheia_forensis/termination/schemas/DeterminismEnvelopeSchema_1.json
5:  "description": "Mandatory determinism envelope binding for all Subsystem 6 artifacts.",

src/aletheia_forensis/termination/tests/test_undefined_behavior_halts.py
16:    Any structurally incomplete artifact MUST hard-fail.

src/aletheia_forensis/termination/determinism.py
6:required for every Subsystem 6 artifact, exactly as specified in
9:Artifacts are correct ONLY within their determinism envelope.
10:Any change to any envelope component requires a NEW artifact ID.
22:    Every artifact MUST bind to this envelope.
43:    def requires_new_artifact(self, other: "DeterminismEnvelope") -> bool:
48:        ANY change requires a new artifact.

src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
7:from .validate import validate_artifact
276:        validate_artifact(obj)
328:                validate_artifact(obj)
350:                validate_artifact(c)
387:            validate_artifact(obj)
419:        validate_artifact(out)

src/aletheia_forensis/termination/tests/test_determinism_envelope_binding.py
25:def test_identical_envelopes_do_not_require_new_artifact():
33:    assert not a.requires_new_artifact(b)
36:def test_any_change_requires_new_artifact():
38:    ANY change to ANY envelope field MUST require a new artifact.
55:        assert base.requires_new_artifact(v)

src/aletheia_forensis/dupe_mislabel/duplicate_object.py
8:from .validate import validate_artifact
283:    # Build artifact core (exclude timestamp from ID material to preserve determinism)
307:    validate_artifact(obj)

src/aletheia_forensis/advisory/post_run.py
53:    # OPTIONAL authoritative artifacts for richer explanation (read-only)

src/aletheia_forensis/advisory/ids.py
3:Deterministic ID generation for AdvisoryPacket artifacts.

src/aletheia_forensis/dupe_mislabel/mislabel_object.py
9:from .validate import validate_artifact
115:    # artifact-level evidence link
246:    validate_artifact(obj)

src/aletheia_forensis/advisory/retrieval_validate.py
3:Structural validation for RetrievalSet artifacts.
105:    Dict-level validation for RetrievalSet artifacts.

src/aletheia_forensis/identity/ids.py
85:    Deterministic ID for a CutDescriptor artifact.
97:    Deterministic ID for an IdentityObject artifact.

src/aletheia_forensis/advisory/retrieval_object.py
3:Typed wrapper for RetrievalSet artifacts (READ-ONLY).

src/aletheia_forensis/dupe_mislabel/validate.py
48:def validate_artifact(obj: Dict[str, Any]) -> None:

src/aletheia_forensis/identity/build.py
24:    - Returned artifact is schema-valid and invariant-checked

src/aletheia_forensis/tests/test_evidence_object.py
3:from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
27:def test_evidence_object_persist_idempotent(tmp_path: Path):
37:    p1 = persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)
38:    p2 = persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)

src/aletheia_forensis/advisory/object.py
3:Typed wrapper for AdvisoryPacket artifacts.

src/aletheia_forensis/dupe_mislabel/correction_plan.py
8:from .validate import validate_artifact
156:    validate_artifact(obj)

src/aletheia_forensis/identity/object.py
30:    Validate an IdentityObject artifact and enforce deterministic invariants.

src/aletheia_forensis/advisory/schemas/RetrievalSetSchema_1.json
5:  "description": "Immutable retrieval cache artifact used by Subsystem 8 (advisory only). Live retrieval at render time is forbidden.",

src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py
3:from aletheia_forensis.dupe_mislabel.validate import validate_artifact
21:def test_validate_artifact_unknown_schema_version_hard_fails_fast():
28:        validate_artifact({"schema_version": "DuplicateClusterSchema:999"})
31:        validate_artifact({"schema_version": "CorrectionPlanSchema:999"})
34:        validate_artifact({"schema_version": "MislabelObjectSchema:999"})

src/aletheia_forensis/toolchain/persist.py
13:class ToolchainManifestPersistError(RuntimeError):
14:    code = "TOOLCHAIN_MANIFEST_PERSIST_ERROR"
17:def persist_toolchain_manifest(
23:    Write-once, idempotent persistence.
27:    - Requires stored toolchain_manifest_id matches recomputed ID
28:    - Stores as canonical JSON bytes under:
29:        evidence_store/objects/blake3/<toolchain_manifest_id>.json
46:        raise ToolchainManifestPersistError(
60:        raise ToolchainManifestPersistError(
66:    tmp.write_bytes(payload_bytes)

src/aletheia_forensis/tests/test_toolchain_manifest_persist.py
9:from aletheia_forensis.toolchain.persist import (
10:    persist_toolchain_manifest,
11:    ToolchainManifestPersistError,
21:def test_toolchain_manifest_persist_write_once_and_idempotent():
30:        root = Path(td) / "evidence_store"
31:        p1 = persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m)
32:        p2 = persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m)
37:def test_toolchain_manifest_persist_collision_different_bytes_hard_fails():
50:        root = Path(td) / "evidence_store"
51:        persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m1)
52:        with pytest.raises(ToolchainManifestPersistError):
53:            persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m2)

src/aletheia_forensis/advisory/tests/test_cli.py
110:    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
147:    rs_path.write_text(json.dumps(rs, sort_keys=True), encoding="utf-8")
152:    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
192:    p.write_bytes(b"\xef\xbb\xbf" + json.dumps(pkt, sort_keys=True).encode("utf-8"))
214:    p.write_bytes(json.dumps(pkt, sort_keys=True).encode("utf-8") + b"\nGARBAGE")
235:    p.write_bytes(b"\xff\xfe\xfa\xfb")
257:    p.write_bytes(b"a" * (5 * 1024 * 1024 + 1))
286:    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
314:    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
342:    real.write_text(json.dumps(rs, sort_keys=True), encoding="utf-8")
352:    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
379:    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
401:    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
428:                str((tmp_path / "bad_utf8.json").write_bytes(b"\xff\xfe\xfa\xfb") or (tmp_path / "bad_utf8.json")),
453:    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")

src/aletheia_forensis/safety/ids.py
9:def safety_artifact_id(payload: Dict[str, Any]) -> str:
11:    Compute a deterministic safety artifact ID.
17:    - artifact_type

src/aletheia_forensis/advisory/explain.py
3:Explanation-only adapters over authoritative artifacts.

src/aletheia_forensis/termination/validate.py
5:This module is the single validation gate for Subsystem 6 artifacts.

src/aletheia_forensis/safety/tests/test_evaluator_structural_halts.py
18:        upstream_artifacts=None,
22:    assert isinstance(res.stop_artifact, dict)
28:        "artifact_type": "SafetyPlan",
40:        upstream_artifacts=None,
44:    assert isinstance(res.stop_artifact, dict)

src/aletheia_forensis/safety/schemas/RejectionRecordSchema_1.json
8:    "artifact_type",
9:    "artifact_id",
19:    "artifact_type": { "const": "RejectionRecord" },
20:    "artifact_id": { "type": "string", "minLength": 10 },

src/aletheia_forensis/tests/test_policy_snapshot_store.py
4:from aletheia_forensis.policy.snapshot_store import (
5:    persist_policy_snapshot,
10:def test_policy_snapshot_persistence_idempotent_and_immutable():
15:        r1 = persist_policy_snapshot(
25:        r2 = persist_policy_snapshot(
41:        r1 = persist_policy_snapshot(
51:        p.write_text(txt.replace('"x":1', '"x":2'), "utf-8")
54:            persist_policy_snapshot(
70:            persist_policy_snapshot(

src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py
3:from aletheia_forensis.dupe_mislabel.validate import validate_artifact
9:        validate_artifact({"schema_version": "DuplicateClusterSchema:1"})
31:        validate_artifact(obj)
36:        validate_artifact({"schema_version": "CorrectionPlanSchema:1"})

src/aletheia_forensis/advisory/tests/test_cli_contract.py
61:def _write_valid_packet(path: Path) -> None:
72:    path.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
77:    _write_valid_packet(p)
99:    _write_valid_packet(p)
149:    _write_valid_packet(p)

src/aletheia_forensis/safety/tests/test_rejection_record.py
3:from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact
13:        "artifact_type": "RejectionRecord",
14:        "artifact_id": _fake_id("r"),
22:    validate_safety_artifact(obj)
28:        "artifact_type": "RejectionRecord",
29:        "artifact_id": _fake_id("r"),
38:        validate_safety_artifact(obj)

src/aletheia_forensis/advisory/tests/test_non_consumption.py
13:subsystem starts importing advisory artifacts directly, it risks authority leakage.

src/aletheia_forensis/toolchain/build.py
69:    # Persisted artifact includes created_utc and the computed id.

src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py
4:    validate_artifact,
17:def test_validate_artifact_rejects_missing_schema_version():
19:        validate_artifact({"x": 1})
25:def test_validate_artifact_rejects_unknown_schema_version():
27:        validate_artifact({"schema_version": "NopeSchema:999"})
33:def test_validate_artifact_accepts_minimal_duplicate_object_shape():
63:    validate_artifact(obj)  # MUST NOT raise

src/aletheia_forensis/safety/schemas/ApprovalRequestSchema_1.json
8:    "artifact_type",
9:    "artifact_id",
20:    "artifact_type": { "const": "ApprovalRequest" },
21:    "artifact_id": { "type": "string", "minLength": 10 },

src/aletheia_forensis/advisory/cli.py
7:- it only validates and renders existing advisory artifacts

src/aletheia_forensis/toolchain/__init__.py
10:from .persist import persist_toolchain_manifest
19:    "persist_toolchain_manifest",

src/aletheia_forensis/safety/schemas/PlanSchema_1.json
8:    "artifact_type",
16:    "artifact_type": { "const": "SafetyPlan" },

src/aletheia_forensis/advisory/tests/test_schema_immutability.py
5:These schemas define the acceptance boundary for advisory artifacts.

src/aletheia_forensis/core/constants.py
6:EVIDENCE_STORE = PROJECT_ROOT / "evidence_store"
8:OBJECTS_DIR = EVIDENCE_STORE / "objects" / "blake3"
9:ARTIFACTS_DIR = EVIDENCE_STORE / "artifacts" / "blake3"
10:SNAPSHOTS_DIR = EVIDENCE_STORE / "snapshots" / "blake3"
11:LOCKS_DIR = EVIDENCE_STORE / "locks"

src/aletheia_forensis/safety/schemas/StopArtifactSchema_1.json
3:  "title": "SafetyStopArtifactSchema:1",
8:    "artifact_type",
9:    "artifact_id",
18:    "schema_version": { "const": "SafetyStopArtifactSchema:1" },
19:    "artifact_type": { "const": "StopArtifact" },
20:    "artifact_id": { "type": "string", "minLength": 10 },

src/aletheia_forensis/safety/tests/test_build_min.py
5:    build_stop_artifact,
29:    assert r["artifact_id"].startswith("blake3:")
75:def test_build_stop_artifact_min():
76:    r = build_stop_artifact(

src/aletheia_forensis/advisory/retrieval_ids.py
3:Deterministic ID generation for RetrievalSet artifacts.

src/aletheia_forensis/safety/tests/test_evaluator_policy_rejection.py
14:        "artifact_type": "SafetyPlan",
26:        upstream_artifacts=None,

src/aletheia_forensis/tests/test_quality_persist.py
8:from aletheia_forensis.quality.persist import (
9:    persist_quality_object,
10:    QualityPersistenceCollisionError,
11:    QualityPersistenceDeterminismError,
32:def test_persist_quality_object_write_once(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
35:        import aletheia_forensis.quality.persist as persist_mod  # noqa: F401
37:            "aletheia_forensis.quality.persist.validate_quality_object",
44:    root = tmp_path / "evidence_store"
47:    p = persist_quality_object(root_evidence_dir=root, quality_object=qo)
52:def test_persist_quality_object_idempotent(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
55:            "aletheia_forensis.quality.persist.validate_quality_object",
62:    root = tmp_path / "evidence_store"
65:    p1 = persist_quality_object(root_evidence_dir=root, quality_object=qo)
66:    p2 = persist_quality_object(root_evidence_dir=root, quality_object=qo)
71:def test_persist_quality_object_collision_different_bytes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
74:            "aletheia_forensis.quality.persist.validate_quality_object",
81:    root = tmp_path / "evidence_store"
86:    persist_quality_object(root_evidence_dir=root, quality_object=qo1)
87:    with pytest.raises(QualityPersistenceCollisionError):
88:        persist_quality_object(root_evidence_dir=root, quality_object=qo2)
91:def test_persist_quality_object_determinism_mismatch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
94:            "aletheia_forensis.quality.persist.validate_quality_object",
112:    root = tmp_path / "evidence_store"
115:    with pytest.raises(QualityPersistenceDeterminismError):
116:        persist_quality_object(root_evidence_dir=root, quality_object=qo)

src/aletheia_forensis/runners/quality_snapshot.py
22:      - persists each QualityObject using write-once idempotent persistence
23:      - returns the list of artifact paths
29:    from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore
34:        p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)

src/aletheia_forensis/tests/test_quality_snapshot_runner.py
9:def test_run_quality_snapshot_calls_build_and_persist(tmp_path: Path, monkeypatch):
10:    root = tmp_path / "evidence_store"
12:    calls = {"build": [], "persist": []}
16:        # Return a stub object with an ID-like attribute expected by persistence
19:    def fake_persist_quality_object(*, root_evidence_dir, quality_object):
20:        calls["persist"].append((root_evidence_dir, quality_object.quality_object_id))
23:        p.write_text("{}", encoding="utf-8")
32:        "aletheia_forensis.quality.persist.persist_quality_object",
33:        fake_persist_quality_object,
48:    assert len(calls["persist"]) == 2

src/aletheia_forensis/tests/test_evidence_snapshot_persist_min.py
4:from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
11:def test_persist_evidence_snapshot_idempotent_and_write_once():
23:        root = Path(td) / "evidence_store"
25:        r1 = persist_evidence_snapshot(
31:        r2 = persist_evidence_snapshot(

src/aletheia_forensis/safety/schemas/ApprovalRecordSchema_1.json
8:    "artifact_type",
9:    "artifact_id",
21:    "artifact_type": { "const": "ApprovalRecord" },
22:    "artifact_id": { "type": "string", "minLength": 10 },

src/aletheia_forensis/tests/test_evidence_gap.py
3:from aletheia_forensis.evidence.gap import EvidenceGap, persist_evidence_gap_immutable
22:def test_evidence_gap_persist_idempotent(tmp_path: Path):
29:    p1 = persist_evidence_gap_immutable(evidence_store_root=tmp_path, gap=gap)
30:    p2 = persist_evidence_gap_immutable(evidence_store_root=tmp_path, gap=gap)

src/aletheia_forensis/archive/ids.py
6:Deterministic ID generation for **Subsystem 7 — Naming & Archive** artifacts.

src/aletheia_forensis/safety/schemas/DryRunReportSchema_1.json
8:    "artifact_type",
9:    "artifact_id",
22:    "artifact_type": { "const": "DryRunReport" },
23:    "artifact_id": { "type": "string", "minLength": 10 },

src/aletheia_forensis/evidence/gap.py
9:from aletheia_forensis.storage.atomic import atomic_write_bytes
73:def _gap_path(evidence_store_root: Path, gap_id: str) -> Path:
76:        evidence_store_root
84:def persist_evidence_gap_immutable(
86:    evidence_store_root: Path,
89:    path = _gap_path(evidence_store_root, gap.gap_id)
105:        atomic_write_bytes(path, data)

src/aletheia_forensis/evidence/snapshot.py
140:from aletheia_forensis.storage.atomic import atomic_write_bytes
166:def persist_evidence_snapshot(
174:    Subsystem 1 persistence rules:
234:        atomic_write_bytes(out_path, canonical_json_bytes(record) + b"\n")

src/aletheia_forensis/safety/validate.py
13:    """Hard-fail for any safety artifact schema incompatibility or invalid payload."""
35:    "SafetyStopArtifactSchema:1": _SchemaRef(
36:        "SafetyStopArtifactSchema:1", "StopArtifactSchema_1.json"
80:def validate_safety_artifact(obj: Mapping[str, Any]) -> None:
82:    Validate a Safety subsystem artifact.
106:    validate_safety_artifact(_require_schema_version(obj, "SafetyPlanSchema:1"))
110:    validate_safety_artifact(_require_schema_version(obj, "SafetyDryRunReportSchema:1"))
114:    validate_safety_artifact(_require_schema_version(obj, "SafetyApprovalRequestSchema:1"))
118:    validate_safety_artifact(_require_schema_version(obj, "SafetyApprovalRecordSchema:1"))
121:def validate_stop_artifact_strict(obj: Mapping[str, Any]) -> None:
122:    validate_safety_artifact(_require_schema_version(obj, "SafetyStopArtifactSchema:1"))
126:    validate_safety_artifact(_require_schema_version(obj, "SafetyRejectionRecordSchema:1"))

src/aletheia_forensis/safety/build.py
6:from aletheia_forensis.safety.ids import safety_artifact_id
11:from aletheia_forensis.safety.validate import validate_safety_artifact
15:    # Human-readable timestamp for artifacts. MUST NOT affect deterministic IDs.
19:def _finalize_artifact(obj: Dict[str, Any]) -> Dict[str, Any]:
22:    - artifact_id must be a pure function of deterministic fields.
23:    - created_utc must not influence artifact_id.
26:    1) compute artifact_id without created_utc
30:    if "artifact_id" in obj:
32:            "artifact builder attempted to finalize an object that already has artifact_id"
36:    obj["artifact_id"] = safety_artifact_id(obj)
41:    validate_safety_artifact(obj)
60:        "artifact_type": "DryRunReport",
77:    return _finalize_artifact(obj)
104:        "artifact_type": "ApprovalRequest",
108:        "dry_run_report_id": dry_run_report["artifact_id"],
118:    return _finalize_artifact(obj)
138:        "artifact_type": "ApprovalRecord",
153:    return _finalize_artifact(obj)
156:def build_stop_artifact(
167:    Build a StopArtifact.
170:    - SafetyStopArtifactSchema:1 does NOT allow 'notes' (additionalProperties=false).
172:      serialize it onto the StopArtifact object.
177:        "schema_version": "SafetyStopArtifactSchema:1",
178:        "artifact_type": "StopArtifact",
190:    return _finalize_artifact(obj)

src/aletheia_forensis/evidence/object.py
11:from aletheia_forensis.storage.atomic import atomic_write_bytes
110:def _object_path(evidence_store_root: Path, evidence_object_id: str) -> Path:
113:        evidence_store_root
121:def persist_evidence_object_immutable(
123:    evidence_store_root: Path,
126:    path = _object_path(evidence_store_root, obj.evidence_object_id)
142:        atomic_write_bytes(path, data)

src/aletheia_forensis/safety/tests/test_validate.py
3:from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact
13:        "artifact_type": "DryRunReport",
14:        "artifact_id": _fake_id("d"),
30:    validate_safety_artifact(obj)
36:        "artifact_type": "ApprovalRequest",
37:        "artifact_id": _fake_id("a"),
49:    validate_safety_artifact(obj)
55:        "artifact_type": "ApprovalRecord",
56:        "artifact_id": _fake_id("r"),
66:    validate_safety_artifact(obj)
69:def test_stop_artifact_valid_minimal():
71:        "schema_version": "SafetyStopArtifactSchema:1",
72:        "artifact_type": "StopArtifact",
73:        "artifact_id": _fake_id("s"),
81:    validate_safety_artifact(obj)
86:        validate_safety_artifact({"schema_version": "SafetyDryRunReportSchema:999"})
91:        validate_safety_artifact({"artifact_type": "DryRunReport"})
96:        "schema_version": "SafetyStopArtifactSchema:1",
97:        "artifact_type": "StopArtifact",
98:        "artifact_id": _fake_id("s"),
107:        validate_safety_artifact(obj)

src/aletheia_forensis/safety/tests/test_evaluator_happy_path.py
28:        "artifact_type": "SafetyPlan",
41:        upstream_artifacts=None,

src/aletheia_forensis/safety/tests/test_approval_validation.py
3:from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact
13:        "artifact_type": "ApprovalRequest",
14:        "artifact_id": _fake_id("a"),
26:    validate_safety_artifact(obj)
32:        "artifact_type": "ApprovalRequest",
33:        "artifact_id": _fake_id("a"),
46:        validate_safety_artifact(obj)
52:        "artifact_type": "ApprovalRecord",
53:        "artifact_id": _fake_id("r"),
63:    validate_safety_artifact(obj)

src/aletheia_forensis/archive/output.py
4:Archive Subsystem — Canonical Output Artifacts (IMPLEMENTATION ONLY)
106:    Final output artifact of **Subsystem 7 — Naming & Archive**.

src/aletheia_forensis/safety/rejection.py
6:from aletheia_forensis.safety.ids import safety_artifact_id
7:from aletheia_forensis.safety.validate import validate_safety_artifact
11:    # Human-readable timestamp only; must not influence artifact_id.
30:    - StopArtifactSchema:1 forbids notes/extra props; when detail is needed it must
35:    - artifact_id MUST be computed before created_utc is added.
46:        "artifact_type": "RejectionRecord",
58:    obj["artifact_id"] = safety_artifact_id(obj)
61:    validate_safety_artifact(obj)

src/aletheia_forensis/archive/assemble.py
6:Assembles the final, canonical CatalogOutput artifact from

src/aletheia_forensis/archive/object.py
13:- Toolchain manifest binding (required for persisted artifacts)

src/aletheia_forensis/archive/README.md
3:This directory contains the **implementation-only** artifacts for

src/aletheia_forensis/safety/evaluator_types.py
21:    - upstream_artifacts
27:    # Optional but supported throughout Safety artifacts.
34:    # We keep it explicit rather than reusing upstream_artifacts for clarity.
37:    # Optional: upstream artifacts included only for traceability / explanation.
38:    upstream_artifacts: Optional[Sequence[JsonDict]] = None
51:    stop_artifact: JsonDict

src/aletheia_forensis/safety/tests/test_evaluator_determinism.py
16:        "artifact_type": "SafetyPlan",
27:    - artifact_id must be deterministic for identical inputs
45:        upstream_artifacts=None,
54:        upstream_artifacts=None,
66:    # The deterministic identity of the artifact must match.
67:    assert r1.dry_run_report.get("artifact_id") == r2.dry_run_report.get("artifact_id")

src/aletheia_forensis/safety/tests/test_plan_validation.py
3:from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact
13:        "artifact_type": "SafetyPlan",
19:    validate_safety_artifact(obj)
25:        "artifact_type": "SafetyPlan",
32:        validate_safety_artifact(obj)

src/aletheia_forensis/archive/presentation.py
14:- toolchain_manifest_id propagated for persisted artifact graph completeness

src/aletheia_forensis/storage/atomic.py
21:def atomic_write_bytes(path: Path, data: bytes) -> None:
24:    Used for canonical JSON artifacts that must not undergo re-encoding.

src/aletheia_forensis/safety/evaluator.py
15:    build_stop_artifact,
24:    validate_stop_artifact_strict,
45:    StopArtifactSchema:1 does not allow notes or extra properties.
61:    stop = build_stop_artifact(
69:    validate_stop_artifact_strict(stop)
70:    return SafetyStopResult(kind="STOP", stop_artifact=stop)
134:    # 1) Strict plan schema validation (hard-fail => StopArtifact).

src/aletheia_forensis/archive/build.py
18:- All persisted artifacts bind evidence_snapshot_id, policy_snapshot_id,

src/aletheia_forensis/safety/__init__.py
5:from .validate import SafetySchemaError, validate_safety_artifact
10:    build_stop_artifact,
20:    "validate_safety_artifact",
24:    "build_stop_artifact",
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `8a6fc9b5-d21b-4c3a-9ebc-dbccfb6eabb0`

(deck@steamdeck aletheia-forensis)$ sed -n '1,220p' src/aletheia_forensis/run_library.py
"""
Aletheia Forensis — Authoritative Runtime Entry Point

This module is the ONLY supported execution entry point for the system.

Rules enforced:
- No runner may return results directly
- All execution paths MUST terminate through Subsystem 6
- Exactly one TerminalOutput is always produced
- Bypass attempts HARD FAIL
"""

from typing import Iterable, Sequence

from aletheia_forensis.termination.orchestrator import (
    orchestrate_termination,
    TerminationResult,
    TerminationOrchestrationError,
)
from aletheia_forensis.termination.claims import Claim


class RuntimeExecutionError(RuntimeError):
    """
    Raised when runtime execution violates termination governance.
    """
    pass


def run_library(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],
) -> TerminationResult:
    """
    Execute the Aletheia Forensis runtime and FORCE termination.

    This function is intentionally narrow:
    - It accepts evaluated claims only
    - It always returns a TerminationResult
    - It is not permitted to return intermediate data

    Any attempt to bypass termination is illegal.
    """

    # Defensive: claims must already be evaluated
    for claim in evaluated_claims:
        if not isinstance(claim, Claim):
            raise RuntimeExecutionError(
                "run_library received non-Claim object"
            )

    try:
        return orchestrate_termination(
            evaluated_claims=evaluated_claims,
            all_claim_ids=all_claim_ids,
        )
    except TerminationOrchestrationError as e:
        raise RuntimeExecutionError(
            f"Termination orchestration failed: {e}"
        ) from e
(deck@steamdeck aletheia-forensis)$ 

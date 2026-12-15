# Identity build, validation and persistence source evidence

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9j. AI Operator _ Library Doctor_698bd846-c1cc-8333-9f84-7c12e700cb8b.raw.json` (blob `51c0399149a8112092982a8da11d6c442b763b11`); Markdown blob `572b94a8d83186734ef3b35c4be6826b66d1d86b`. Historical evidence only, not new authorization or runtime certification.

## Source user message `094e23f1-13a6-44cc-bbda-7faf28f8f57e`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,260p' src/aletheia_forensis/schema/schemas/identity_object.schema.json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://aletheia-forensis.local/schema/identity_object.schema.json",
  "title": "IdentityObject",
  "type": "object",
  "required": [
    "schema_version",
    "identity_object_id",
    "identity_id",
    "identity_decision_id",
    "file_id",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "stop_state",
    "identity_confidence",
    "safe_for_action",
    "identity_components",
    "cut_descriptor_id",
    "evidence_ids",
    "evidence_gap_ids",
    "determinism_envelope",
    "citations",
    "rejected_hypotheses",
    "created_at"
  ],
  "properties": {
    "schema_version": {
      "type": "string",
      "enum": ["IdentityObjectSchema:1.0"]
    },
    "identity_object_id": {
      "type": "string",
      "description": "Stable content-addressed identifier for this IdentityObject instance (decision artifact)."
    },
    "identity_id": {
      "type": "string",
      "description": "Stable identity grouping node id (title/year/cut boundary + policy/ruleset)."
    },
    "identity_decision_id": {
      "type": "string",
      "description": "Deterministic decision closure hash (identity_id + evidence basis + envelope)."
    },
    "file_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$",
      "description": "Authoritative bytes hash of the file (which bytes are being evaluated)."
    },
    "evidence_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$",
      "description": "Immutable snapshot binding for all authoritative evidence referenced."
    },
    "policy_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$",
      "description": "Immutable policy binding for the rules used."
    },
    "ruleset_id": {
      "type": "string",
      "description": "Optional: named ruleset within a policy snapshot (if you introduce this concept)."
    },
    "stop_state": {
      "type": "string",
      "enum": [
        "RESOLVED",
        "UNKNOWN",
        "UNKNOWN_PENDING",
        "BLOCKED_HUMAN",
        "CONFLICT",
        "HALT_CONFLICT",
        "HALT_STRUCTURAL"
      ]
    },
    "identity_confidence": {
      "type": "string",
      "enum": ["CONFIRMED", "AMBIGUOUS", "UNKNOWN"]
    },
    "safe_for_action": {
      "type": "string",
      "enum": ["SAFE_FOR_ACTION", "NOT_SAFE_FOR_ACTION"],
      "description": "Safety-compatible gating field for Subsystem 5 consumption."
    },
    "identity_components": {
      "type": "object",
      "required": ["title", "release_year", "cut_descriptor_id"],
      "properties": {
        "title": { "type": "string", "minLength": 1 },
        "release_year": {
          "oneOf": [
            { "type": "integer", "minimum": 1888, "maximum": 2200 },
            { "type": "string", "enum": ["UNKNOWN"] }
          ]
        },
        "cut_descriptor_id": {
          "oneOf": [
            { "type": "string", "not": { "enum": ["UNKNOWN"] } },
            { "type": "string", "enum": ["UNKNOWN"] }
          ]
        }
      },
      "additionalProperties": true
    },
    "cut_descriptor_id": {
      "type": "string",
      "description": "Canonical identity-defining CutDescriptor id. Must exist and be stable when stop_state=RESOLVED."
    },
    "evidence_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
      "minItems": 1
    },
    "evidence_gap_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
      "minItems": 0
    },
    "citations": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "required": ["evidence_id", "probe_id_or_claim_type"],
        "properties": {
          "evidence_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
          "probe_id_or_claim_type": { "type": "string", "minLength": 1 },
          "mutual_exclusion_group": { "type": "string" },
          "artifact_locator": {
            "type": "object",
            "description": "Optional structured pointer only. No excerpts."
          }
        },
        "additionalProperties": true
      }
    },
    "rejected_hypotheses": {
      "type": "array",
      "description": "Explicit rejected hypotheses list with reasons + evidence ids.",
      "items": {
        "type": "object",
        "required": ["hypothesis", "reason", "evidence_ids"],
        "properties": {
          "hypothesis": { "type": "string", "minLength": 1 },
          "reason": { "type": "string", "minLength": 1 },
          "evidence_ids": {
            "type": "array",
            "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
            "minItems": 1
          }
        },
        "additionalProperties": true
      }
    },
    "determinism_envelope": {
      "type": "object",
      "required": [
        "file_id",
        "extractors",
        "schema_versions",
        "policy_snapshot_id",
        "evidence_snapshot_id",
        "model_hash",
        "advisory_retrieval_set_id"
      ],
      "properties": {
        "file_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
        "extractors": {
          "type": "array",
          "minItems": 1,
          "items": {
            "type": "object",
            "required": ["binary_hash", "config_hash"],
            "properties": {
              "binary_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
              "config_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
            },
            "additionalProperties": true
          }
        },
        "schema_versions": {
          "type": "object",
          "description": "Record schema versions for all referenced artifacts.",
          "additionalProperties": { "type": "string", "minLength": 1 }
        },
        "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
        "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
        "model_hash": {
          "description": "If no ML is used, set explicitly to 'NONE' (no implicit defaults).",
          "oneOf": [
            { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
            { "type": "string", "enum": ["NONE"] }
          ]
        },
        "advisory_retrieval_set_id": {
          "description": "If no advisory is referenced, set explicitly to 'NONE'.",
          "oneOf": [
            { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
            { "type": "string", "enum": ["NONE"] }
          ]
        }
      },
      "additionalProperties": true
    },
    "created_at": {
      "type": "string",
      "format": "date-time"
    }
  },
  "allOf": [
    {
      "if": {
        "properties": { "stop_state": { "const": "RESOLVED" } },
        "required": ["stop_state"]
      },
      "then": {
        "properties": {
          "identity_confidence": { "const": "CONFIRMED" },
          "safe_for_action": { "const": "SAFE_FOR_ACTION" }
        }
      }
    },
    {
      "if": {
        "properties": {
          "stop_state": {
            "enum": [
              "UNKNOWN",
              "UNKNOWN_PENDING",
              "BLOCKED_HUMAN",
              "CONFLICT",
              "HALT_CONFLICT",
              "HALT_STRUCTURAL"
            ]
          }
        },
        "required": ["stop_state"]
      },
      "then": {
        "properties": {
          "safe_for_action": { "const": "NOT_SAFE_FOR_ACTION" }
        }
      }
    }
  ],
  "additionalProperties": true
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c07afaed-67f9-4c56-babd-5e4674d5296b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n "identity_snapshot|IdentityObjectSchema|identity_object_id|persist_identity|identity_store|artifacts.*identity" src/aletheia_forensis
src/aletheia_forensis/archive/schemas/ArchiveEntrySchema_1.json
10:    "identity_object_id"
28:    "identity_object_id": {

src/aletheia_forensis/archive/schemas/ArchiveListSchema_1.json
34:          "identity_object_id",
40:          "identity_object_id": {

src/aletheia_forensis/archive/build.py
110:        identity_object_id = item["identity_object_id"]
164:                identity_object_id=identity_object_id,

src/aletheia_forensis/archive/presentation.py
32:    identity_object_id: str
67:    1. identity_object_id (primary, stable)
72:        row.identity_object_id,
113:                identity_object_id=e.identity_object_id,

src/aletheia_forensis/archive/object.py
70:    identity_object_id: str
89:        _require_non_empty("identity_object_id", self.identity_object_id)
108:            "identity_object_id": self.identity_object_id,
121:            "identity_object_id": self.identity_object_id,

src/aletheia_forensis/dupe_mislabel/schemas/mislabel_object.schema.json
66:      "required": ["identity_object_id", "identity_stop_state", "identity_scope_key"],
68:        "identity_object_id": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" },

src/aletheia_forensis/archive/tests/test_catalog_assemble.py
29:            "identity_object_id": "blake3:identity1",
113:            "identity_object_id": "blake3:identityB",
120:            "identity_object_id": "blake3:identityA",
148:    # Deterministic ordering by identity_object_id
149:    assert rows[0].identity_object_id == "blake3:identityA"
150:    assert rows[1].identity_object_id == "blake3:identityB"
156:            "identity_object_id": "blake3:identity1",

src/aletheia_forensis/schema/schemas/identity_object.schema.json
8:    "identity_object_id",
29:      "enum": ["IdentityObjectSchema:1.0"]
31:    "identity_object_id": {

src/aletheia_forensis/archive/tests/test_catalog_build.py
27:            "identity_object_id": "blake3:identity1",
73:            "identity_object_id": "blake3:identity2",

src/aletheia_forensis/dupe_mislabel/identity_scope.py
27:    identity_object_id: Optional[str],
34:    identity_scope_key = HASH(identity_object_id || cut_descriptor_id)
38:      - identity_object_id present
61:    if not identity_object_id:
76:        {"identity_object_id": identity_object_id, "cut_descriptor_id": cut_descriptor_id}

src/aletheia_forensis/dupe_mislabel/duplicate_object.py
87:    identity_object_id: Optional[str],
92:    identity_scope_key = HASH(identity_object_id || cut_descriptor_id)
95:      - identity_object_id present
107:    if identity_object_id is None or not isinstance(identity_object_id, str) or not identity_object_id:
115:        {"identity_object_id": identity_object_id, "cut_descriptor_id": cut_descriptor_id}
137:    identity_object_id: Optional[str] = None,
161:        identity_object_id=identity_object_id,

src/aletheia_forensis/dupe_mislabel/mislabel_object.py
110:    identity_object_id: Optional[str],
152:            identity_object_id=identity_object_id,
225:            "identity_object_id": identity_object_id,

src/aletheia_forensis/identity/ids.py
14:IDENTITY_OBJECT_SCHEMA_V1 = "IdentityObjectSchema:1.0"
95:def derive_identity_object_id(identity_object: Mapping[str, Any]) -> str:

src/aletheia_forensis/advisory/explain.py
35:            citations=[identity_obj["identity_object_id"]],

src/aletheia_forensis/identity/build.py
7:    derive_identity_object_id,
22:    - Caller MUST NOT provide identity_object_id
23:    - identity_object_id is derived deterministically
28:    - derives identity_object_id
44:    if "identity_object_id" in material:
46:            "identity_object_id must not be supplied by caller"
58:    # Derive identity_object_id from material (self excluded by design)
60:    derived_id = derive_identity_object_id(obj)
61:    obj["identity_object_id"] = derived_id

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py
118:        identity_object_id=_fake_id("i"),

src/aletheia_forensis/tests/test_identity_object_invariants.py
9:    derive_identity_object_id,
21:    identity_object_id is intentionally a placeholder and must be set per test.
25:        "identity_object_id": "PLACEHOLDER",
50:            "schema_versions": {"IdentityObjectSchema": "1.0"},
67:def _derive_identity_object_id_from_material(obj: dict) -> str:
70:    derive identity_object_id from the correct material
71:    (identity_object_id excluded).
74:    material.pop("identity_object_id")
75:    return derive_identity_object_id(material)
81:    obj["identity_object_id"] = _derive_identity_object_id_from_material(obj)
91:    obj["identity_object_id"] = _fake_id("x")
97:def test_identity_object_fails_if_identity_object_id_missing():
99:    obj.pop("identity_object_id")
105:def test_identity_object_fails_if_identity_object_id_not_string():
107:    obj["identity_object_id"] = 12345
115:    obj["identity_object_id"] = _derive_identity_object_id_from_material(obj)

src/aletheia_forensis/tests/test_identity_object_build.py
19:    Note: identity_object_id is intentionally NOT present.
47:            "schema_versions": {"IdentityObjectSchema": "1.0"},
70:    assert "identity_object_id" in obj
71:    assert isinstance(obj["identity_object_id"], str)
78:    assert "identity_object_id" not in material
83:    material["identity_object_id"] = _fake_id("x")

src/aletheia_forensis/tests/test_identity_object_schema.py
28:        "schema_version": "IdentityObjectSchema:1.0",
29:        "identity_object_id": "blake3:" + "1" * 64,
52:                "IdentityObjectSchema": "1.0",
76:        "schema_version": "IdentityObjectSchema:1.0",
77:        # missing identity_object_id (required)
93:            "schema_versions": {"IdentityObjectSchema": "1.0"},
113:        "schema_version": "IdentityObjectSchema:999.0",
114:        "identity_object_id": "blake3:" + "1" * 64,
130:            "schema_versions": {"IdentityObjectSchema": "999.0"},
150:        "schema_version": "IdentityObjectSchema:1.0",
151:        "identity_object_id": "blake3:" + "1" * 64,
167:            "schema_versions": {"IdentityObjectSchema": "1.0"},

src/aletheia_forensis/tests/test_identity_ids.py
7:    derive_identity_object_id,
63:def test_identity_object_id_is_deterministic_and_format_valid():
66:        "identity_object_id": _fake_id("1"),
86:            "schema_versions": {"IdentityObjectSchema": "1.0"},
97:    a = derive_identity_object_id(ident)
98:    b = derive_identity_object_id(ident)
104:def test_identity_object_id_key_order_does_not_matter_deep():
107:        "identity_object_id": _fake_id("1"),
127:            "schema_versions": {"IdentityObjectSchema": "1.0"},
148:            "schema_versions": {"IdentityObjectSchema": "1.0"},
168:        "identity_object_id": _fake_id("1"),
172:    assert derive_identity_object_id(ident1) == derive_identity_object_id(ident2)
175:def test_identity_object_id_changes_when_any_material_field_changes():
178:        "identity_object_id": _fake_id("1"),
198:            "schema_versions": {"IdentityObjectSchema": "1.0"},
212:    assert derive_identity_object_id(ident) != derive_identity_object_id(ident2)
220:    ident = {"schema_version": "IdentityObjectSchema:999"}
222:        derive_identity_object_id(ident)
230:        derive_identity_object_id("not a mapping")

src/aletheia_forensis/identity/object.py
7:    derive_identity_object_id,
33:    - identity_object_id MUST equal the deterministic hash of the
34:      IdentityObject with identity_object_id excluded.
50:    if "identity_object_id" not in m:
52:            "IdentityObject missing required field: identity_object_id"
55:    declared_id = m["identity_object_id"]
58:            "identity_object_id must be a string"
62:    # IMPORTANT: identity_object_id is NOT part of its own hash material
65:    material.pop("identity_object_id")
67:    derived_id = derive_identity_object_id(material)
71:            "identity_object_id does not match derived value"

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py
118:        identity_object_id=_fake_id("i"),
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `1c878cb4-12cb-4733-8413-a66eab60b2ab`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n "identity_snapshot|IdentityObjectSchema|identity_object_id|persist_identity|identity_store|artifacts.*identity" src/aletheia_forensis
src/aletheia_forensis/archive/schemas/ArchiveEntrySchema_1.json
10:    "identity_object_id"
28:    "identity_object_id": {

src/aletheia_forensis/archive/schemas/ArchiveListSchema_1.json
34:          "identity_object_id",
40:          "identity_object_id": {

src/aletheia_forensis/archive/build.py
110:        identity_object_id = item["identity_object_id"]
164:                identity_object_id=identity_object_id,

src/aletheia_forensis/archive/presentation.py
32:    identity_object_id: str
67:    1. identity_object_id (primary, stable)
72:        row.identity_object_id,
113:                identity_object_id=e.identity_object_id,

src/aletheia_forensis/archive/object.py
70:    identity_object_id: str
89:        _require_non_empty("identity_object_id", self.identity_object_id)
108:            "identity_object_id": self.identity_object_id,
121:            "identity_object_id": self.identity_object_id,

src/aletheia_forensis/dupe_mislabel/schemas/mislabel_object.schema.json
66:      "required": ["identity_object_id", "identity_stop_state", "identity_scope_key"],
68:        "identity_object_id": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" },

src/aletheia_forensis/archive/tests/test_catalog_assemble.py
29:            "identity_object_id": "blake3:identity1",
113:            "identity_object_id": "blake3:identityB",
120:            "identity_object_id": "blake3:identityA",
148:    # Deterministic ordering by identity_object_id
149:    assert rows[0].identity_object_id == "blake3:identityA"
150:    assert rows[1].identity_object_id == "blake3:identityB"
156:            "identity_object_id": "blake3:identity1",

src/aletheia_forensis/schema/schemas/identity_object.schema.json
8:    "identity_object_id",
29:      "enum": ["IdentityObjectSchema:1.0"]
31:    "identity_object_id": {

src/aletheia_forensis/archive/tests/test_catalog_build.py
27:            "identity_object_id": "blake3:identity1",
73:            "identity_object_id": "blake3:identity2",

src/aletheia_forensis/dupe_mislabel/identity_scope.py
27:    identity_object_id: Optional[str],
34:    identity_scope_key = HASH(identity_object_id || cut_descriptor_id)
38:      - identity_object_id present
61:    if not identity_object_id:
76:        {"identity_object_id": identity_object_id, "cut_descriptor_id": cut_descriptor_id}

src/aletheia_forensis/dupe_mislabel/duplicate_object.py
87:    identity_object_id: Optional[str],
92:    identity_scope_key = HASH(identity_object_id || cut_descriptor_id)
95:      - identity_object_id present
107:    if identity_object_id is None or not isinstance(identity_object_id, str) or not identity_object_id:
115:        {"identity_object_id": identity_object_id, "cut_descriptor_id": cut_descriptor_id}
137:    identity_object_id: Optional[str] = None,
161:        identity_object_id=identity_object_id,

src/aletheia_forensis/dupe_mislabel/mislabel_object.py
110:    identity_object_id: Optional[str],
152:            identity_object_id=identity_object_id,
225:            "identity_object_id": identity_object_id,

src/aletheia_forensis/identity/ids.py
14:IDENTITY_OBJECT_SCHEMA_V1 = "IdentityObjectSchema:1.0"
95:def derive_identity_object_id(identity_object: Mapping[str, Any]) -> str:

src/aletheia_forensis/advisory/explain.py
35:            citations=[identity_obj["identity_object_id"]],

src/aletheia_forensis/identity/build.py
7:    derive_identity_object_id,
22:    - Caller MUST NOT provide identity_object_id
23:    - identity_object_id is derived deterministically
28:    - derives identity_object_id
44:    if "identity_object_id" in material:
46:            "identity_object_id must not be supplied by caller"
58:    # Derive identity_object_id from material (self excluded by design)
60:    derived_id = derive_identity_object_id(obj)
61:    obj["identity_object_id"] = derived_id

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py
118:        identity_object_id=_fake_id("i"),

src/aletheia_forensis/tests/test_identity_object_invariants.py
9:    derive_identity_object_id,
21:    identity_object_id is intentionally a placeholder and must be set per test.
25:        "identity_object_id": "PLACEHOLDER",
50:            "schema_versions": {"IdentityObjectSchema": "1.0"},
67:def _derive_identity_object_id_from_material(obj: dict) -> str:
70:    derive identity_object_id from the correct material
71:    (identity_object_id excluded).
74:    material.pop("identity_object_id")
75:    return derive_identity_object_id(material)
81:    obj["identity_object_id"] = _derive_identity_object_id_from_material(obj)
91:    obj["identity_object_id"] = _fake_id("x")
97:def test_identity_object_fails_if_identity_object_id_missing():
99:    obj.pop("identity_object_id")
105:def test_identity_object_fails_if_identity_object_id_not_string():
107:    obj["identity_object_id"] = 12345
115:    obj["identity_object_id"] = _derive_identity_object_id_from_material(obj)

src/aletheia_forensis/tests/test_identity_object_build.py
19:    Note: identity_object_id is intentionally NOT present.
47:            "schema_versions": {"IdentityObjectSchema": "1.0"},
70:    assert "identity_object_id" in obj
71:    assert isinstance(obj["identity_object_id"], str)
78:    assert "identity_object_id" not in material
83:    material["identity_object_id"] = _fake_id("x")

src/aletheia_forensis/tests/test_identity_object_schema.py
28:        "schema_version": "IdentityObjectSchema:1.0",
29:        "identity_object_id": "blake3:" + "1" * 64,
52:                "IdentityObjectSchema": "1.0",
76:        "schema_version": "IdentityObjectSchema:1.0",
77:        # missing identity_object_id (required)
93:            "schema_versions": {"IdentityObjectSchema": "1.0"},
113:        "schema_version": "IdentityObjectSchema:999.0",
114:        "identity_object_id": "blake3:" + "1" * 64,
130:            "schema_versions": {"IdentityObjectSchema": "999.0"},
150:        "schema_version": "IdentityObjectSchema:1.0",
151:        "identity_object_id": "blake3:" + "1" * 64,
167:            "schema_versions": {"IdentityObjectSchema": "1.0"},

src/aletheia_forensis/tests/test_identity_ids.py
7:    derive_identity_object_id,
63:def test_identity_object_id_is_deterministic_and_format_valid():
66:        "identity_object_id": _fake_id("1"),
86:            "schema_versions": {"IdentityObjectSchema": "1.0"},
97:    a = derive_identity_object_id(ident)
98:    b = derive_identity_object_id(ident)
104:def test_identity_object_id_key_order_does_not_matter_deep():
107:        "identity_object_id": _fake_id("1"),
127:            "schema_versions": {"IdentityObjectSchema": "1.0"},
148:            "schema_versions": {"IdentityObjectSchema": "1.0"},
168:        "identity_object_id": _fake_id("1"),
172:    assert derive_identity_object_id(ident1) == derive_identity_object_id(ident2)
175:def test_identity_object_id_changes_when_any_material_field_changes():
178:        "identity_object_id": _fake_id("1"),
198:            "schema_versions": {"IdentityObjectSchema": "1.0"},
212:    assert derive_identity_object_id(ident) != derive_identity_object_id(ident2)
220:    ident = {"schema_version": "IdentityObjectSchema:999"}
222:        derive_identity_object_id(ident)
230:        derive_identity_object_id("not a mapping")

src/aletheia_forensis/identity/object.py
7:    derive_identity_object_id,
33:    - identity_object_id MUST equal the deterministic hash of the
34:      IdentityObject with identity_object_id excluded.
50:    if "identity_object_id" not in m:
52:            "IdentityObject missing required field: identity_object_id"
55:    declared_id = m["identity_object_id"]
58:            "identity_object_id must be a string"
62:    # IMPORTANT: identity_object_id is NOT part of its own hash material
65:    material.pop("identity_object_id")
67:    derived_id = derive_identity_object_id(material)
71:            "identity_object_id does not match derived value"

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py
118:        identity_object_id=_fake_id("i"),
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n "IdentityObject|identity_object|persist|evidence_store|artifacts|objects|write_bytes|atomic_write|Path\(" src/aletheia_forensis/identity src/aletheia_forensis/runners
src/aletheia_forensis/identity/ids.py
14:IDENTITY_OBJECT_SCHEMA_V1 = "IdentityObjectSchema:1.0"
95:def derive_identity_object_id(identity_object: Mapping[str, Any]) -> str:
97:    Deterministic ID for an IdentityObject artifact.
98:    Uses the entire IdentityObject mapping as authoritative material.
100:    m = _require_mapping(identity_object, what="identity_object")
101:    _require_schema_version(m, supported=SUPPORTED_IDENTITY_OBJECT_SCHEMA_VERSIONS, what="identity_object")

src/aletheia_forensis/identity/object.py
7:    derive_identity_object_id,
16:    Raised when a declared IdentityObject field does not match its
28:def validate_identity_object(identity_object: Mapping[str, Any]) -> Mapping[str, Any]:
30:    Validate an IdentityObject artifact and enforce deterministic invariants.
33:    - identity_object_id MUST equal the deterministic hash of the
34:      IdentityObject with identity_object_id excluded.
41:    m = _require_mapping(identity_object, what="identity_object")
50:    if "identity_object_id" not in m:
52:            "IdentityObject missing required field: identity_object_id"
55:    declared_id = m["identity_object_id"]
58:            "identity_object_id must be a string"
62:    # IMPORTANT: identity_object_id is NOT part of its own hash material
65:    material.pop("identity_object_id")
67:    derived_id = derive_identity_object_id(material)
71:            "identity_object_id does not match derived value"

src/aletheia_forensis/runners/correction_dry_run.py
9:from aletheia_forensis.util.atomic_write import write_json_atomic
13:    plans_root = repo_root / "evidence_store" / "plans" / "correction_plans" / "blake3"
27:    repo_root = Path(args.repo_root)
37:    out_dir = repo_root / "evidence_store" / "reports" / "correction_dry_run" / "blake3"

src/aletheia_forensis/identity/build.py
7:    derive_identity_object_id,
11:    validate_identity_object,
17:def build_identity_object(material: Mapping[str, Any]) -> Mapping[str, Any]:
19:    Construct a validated IdentityObject from authoritative material fields.
22:    - Caller MUST NOT provide identity_object_id
23:    - identity_object_id is derived deterministically
28:    - derives identity_object_id
44:    if "identity_object_id" in material:
46:            "identity_object_id must not be supplied by caller"
58:    # Derive identity_object_id from material (self excluded by design)
60:    derived_id = derive_identity_object_id(obj)
61:    obj["identity_object_id"] = derived_id
64:    return validate_identity_object(obj)

src/aletheia_forensis/runners/quality_snapshot.py
15:    evidence_objects: Iterable[Any],
30:    from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore
38:    for ev in evidence_objects:
94:        p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)
118:    return repo_root / "evidence_store" / "snapshots" / "blake3" / f"blake3_{hexv}.json"
121:def _iter_evidence_objects(repo_root: Path) -> Iterable[dict]:
122:    root = repo_root / "evidence_store" / "objects" / "blake3"
136:    ap.add_argument("root_evidence_dir", help="Target root directory for persisted QualityObjects")
137:    ap.add_argument("--repo-root", required=True, help="Repo root containing config/ and evidence_store/")
140:    ap.add_argument("--print-paths", action="store_true", help="Print persisted paths (one per line)")
143:    repo_root = Path(args.repo_root)
144:    out_root = Path(args.root_evidence_dir)
177:        for ev in _iter_evidence_objects(repo_root):
192:            evidence_objects=matched,

src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
23:    # We cannot rely on object_type (your objects have it NULL / absent).
45:def _load_objects(objects_root: Path) -> List[Dict[str, Any]]:
47:    Load all JSON objects under the EvidenceObject store root.
54:    if not objects_root.exists():
59:        (p for p in objects_root.rglob("*.json") if p.is_file()),
108:    repo_root = Path(args.repo_root)
109:    objects_root = repo_root / "evidence_store" / "objects" / "blake3"
111:    all_objs = _load_objects(objects_root)
128:    # If we still have no EvidenceObjects, that means your pipeline never persisted them.
145:    duplicate_objects: List[Dict[str, Any]] = []
172:                duplicate_objects.append(dup)
184:                        for d in duplicate_objects

src/aletheia_forensis/runners/correction_apply.py
9:from aletheia_forensis.storage.atomic import atomic_write_bytes
68:def _operator_reports_dir(evidence_store_root: Path) -> Path:
69:    return evidence_store_root / "operator_reports"
72:def _persist_operator_report(
74:    evidence_store_root: Path,
78:    out_dir = _operator_reports_dir(evidence_store_root)
92:        atomic_write_bytes(out_path, data)
161:    evidence_store_root: Path,
176:    - Emits an immutable OperatorCorrectionApplyReport to evidence_store_root/operator_reports
203:        _persist_operator_report(
204:            evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id
313:    _persist_operator_report(
314:        evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id

src/aletheia_forensis/runners/correction_plan_snapshot.py
12:def _plans_root(evidence_store_root: Path) -> Path:
13:    return evidence_store_root / "plans" / "correction_plans" / "blake3"
22:def persist_correction_plan_snapshot(
24:    evidence_store_root: Path,
30:    out_dir = _plans_root(evidence_store_root)
40:    evidence_store_root: Path,
43:    path = _plans_root(evidence_store_root) / f"{plan_id.replace(':', '_')}.json"

src/aletheia_forensis/runners/operator_reports.py
14:def _atomic_write_bytes(path: Path, data: bytes) -> None:
24:def persist_doctor_report(
26:    evidence_store_root: Path,
31:      <evidence_store_root>/operator_reports/<doctor_report_id>.json
41:    out_dir = evidence_store_root / "operator_reports"
45:    _atomic_write_bytes(out_path, data)
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `355b0c46-d00b-4222-a7c2-03a3fc8bd385`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n "persist_.*identity|identity.*persist|IdentityObject.*persist|identity_object.*(write|persist|store)|IdentityObjectSchema:1\.0" src/aletheia_forensis
src/aletheia_forensis/identity/ids.py
14:IDENTITY_OBJECT_SCHEMA_V1 = "IdentityObjectSchema:1.0"

src/aletheia_forensis/tests/test_identity_object_schema.py
28:        "schema_version": "IdentityObjectSchema:1.0",
76:        "schema_version": "IdentityObjectSchema:1.0",
150:        "schema_version": "IdentityObjectSchema:1.0",

src/aletheia_forensis/schema/schemas/identity_object.schema.json
29:      "enum": ["IdentityObjectSchema:1.0"]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `25a9f8c7-5fbf-4b8d-9770-644f4c2ea4e2`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n "build_identity_object\(|validate_identity_object\(|derive_identity_object_id\(" src/aletheia_forensis
src/aletheia_forensis/tests/test_identity_object_invariants.py
75:    return derive_identity_object_id(material)
83:    validated = validate_identity_object(obj)
94:        validate_identity_object(obj)
102:        validate_identity_object(obj)
110:        validate_identity_object(obj)
121:        validate_identity_object(mutated)

src/aletheia_forensis/tests/test_identity_object_build.py
67:    obj = build_identity_object(material)
74:    validated = validate_identity_object(obj)
86:        build_identity_object(material)
91:    obj = build_identity_object(material)
97:        validate_identity_object(mutated)

src/aletheia_forensis/tests/test_identity_ids.py
97:    a = derive_identity_object_id(ident)
98:    b = derive_identity_object_id(ident)
172:    assert derive_identity_object_id(ident1) == derive_identity_object_id(ident2)
212:    assert derive_identity_object_id(ident) != derive_identity_object_id(ident2)
222:        derive_identity_object_id(ident)
230:        derive_identity_object_id("not a mapping")

src/aletheia_forensis/identity/ids.py
95:def derive_identity_object_id(identity_object: Mapping[str, Any]) -> str:

src/aletheia_forensis/identity/object.py
28:def validate_identity_object(identity_object: Mapping[str, Any]) -> Mapping[str, Any]:
67:    derived_id = derive_identity_object_id(material)

src/aletheia_forensis/identity/build.py
17:def build_identity_object(material: Mapping[str, Any]) -> Mapping[str, Any]:
60:    derived_id = derive_identity_object_id(obj)
64:    return validate_identity_object(obj)
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `42050014-d6c0-47dc-aa0e-96a963243c50`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,220p' src/aletheia_forensis/identity/build.py && \
echo "-----" && \
sed -n '1,240p' src/aletheia_forensis/identity/object.py && \
echo "-----" && \
sed -n '1,220p' src/aletheia_forensis/identity/ids.py
from __future__ import annotations

import copy
from typing import Mapping, Any

from aletheia_forensis.identity.ids import (
    derive_identity_object_id,
    IDENTITY_OBJECT_SCHEMA_V1,
)
from aletheia_forensis.identity.object import (
    validate_identity_object,
    IdentityInvariantViolation,
)
from aletheia_forensis.identity.ids import InvalidObjectError


def build_identity_object(material: Mapping[str, Any]) -> Mapping[str, Any]:
    """
    Construct a validated IdentityObject from authoritative material fields.

    Rules (LOCKED):
    - Caller MUST NOT provide identity_object_id
    - identity_object_id is derived deterministically
    - Returned artifact is schema-valid and invariant-checked
    - Input material is not mutated

    This function:
    - derives identity_object_id
    - inserts it
    - validates invariants
    - returns a defensive copy

    This function does NOT:
    - infer identity
    - apply policy logic
    - consult advisory data
    """

    if not isinstance(material, Mapping):
        raise InvalidObjectError(
            f"material must be a Mapping[str, Any], got {type(material).__name__}"
        )

    if "identity_object_id" in material:
        raise IdentityInvariantViolation(
            "identity_object_id must not be supplied by caller"
        )

    obj = copy.deepcopy(material)

    # Enforce schema version presence (do not guess)
    if obj.get("schema_version") != IDENTITY_OBJECT_SCHEMA_V1:
        raise IdentityInvariantViolation(
            f"schema_version must be {IDENTITY_OBJECT_SCHEMA_V1!r}"
        )

    # ------------------------------------------------------------------
    # Derive identity_object_id from material (self excluded by design)
    # ------------------------------------------------------------------
    derived_id = derive_identity_object_id(obj)
    obj["identity_object_id"] = derived_id

    # Validate invariants and return a defensive copy
    return validate_identity_object(obj)
-----
from __future__ import annotations

import copy
from typing import Any, Mapping

from aletheia_forensis.identity.ids import (
    derive_identity_object_id,
    UnsupportedSchemaVersionError,
    InvalidObjectError,
    IDENTITY_OBJECT_SCHEMA_V1,
)


class IdentityInvariantViolation(ValueError):
    """
    Raised when a declared IdentityObject field does not match its
    deterministically derived value.
    """
    pass


def _require_mapping(x: Any, *, what: str) -> Mapping[str, Any]:
    if not isinstance(x, Mapping):
        raise InvalidObjectError(f"{what} must be a Mapping[str, Any], got {type(x).__name__}")
    return x


def validate_identity_object(identity_object: Mapping[str, Any]) -> Mapping[str, Any]:
    """
    Validate an IdentityObject artifact and enforce deterministic invariants.

    Invariant:
    - identity_object_id MUST equal the deterministic hash of the
      IdentityObject with identity_object_id excluded.

    This function:
    - hard-fails on any mismatch
    - does not mutate input
    """

    m = _require_mapping(identity_object, what="identity_object")

    schema_version = m.get("schema_version")
    if schema_version != IDENTITY_OBJECT_SCHEMA_V1:
        raise UnsupportedSchemaVersionError(
            schema_version=schema_version,
            supported=(IDENTITY_OBJECT_SCHEMA_V1,),
        )

    if "identity_object_id" not in m:
        raise IdentityInvariantViolation(
            "IdentityObject missing required field: identity_object_id"
        )

    declared_id = m["identity_object_id"]
    if not isinstance(declared_id, str):
        raise IdentityInvariantViolation(
            "identity_object_id must be a string"
        )

    # ------------------------------------------------------------------
    # IMPORTANT: identity_object_id is NOT part of its own hash material
    # ------------------------------------------------------------------
    material = copy.deepcopy(m)
    material.pop("identity_object_id")

    derived_id = derive_identity_object_id(material)

    if declared_id != derived_id:
        raise IdentityInvariantViolation(
            "identity_object_id does not match derived value"
        )

    # Return defensive copy
    return copy.deepcopy(m)
-----
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Mapping

from blake3 import blake3


# ---------------------------------------------------------------------
# Supported schema versions (hard fail on anything else)
# ---------------------------------------------------------------------

IDENTITY_OBJECT_SCHEMA_V1 = "IdentityObjectSchema:1.0"
CUT_DESCRIPTOR_SCHEMA_V1 = "CutDescriptorSchema:1.0"

SUPPORTED_IDENTITY_OBJECT_SCHEMA_VERSIONS = {IDENTITY_OBJECT_SCHEMA_V1}
SUPPORTED_CUT_DESCRIPTOR_SCHEMA_VERSIONS = {CUT_DESCRIPTOR_SCHEMA_V1}


# ---------------------------------------------------------------------
# Errors
# ---------------------------------------------------------------------

@dataclass(frozen=True)
class UnsupportedSchemaVersionError(ValueError):
    schema_version: str
    supported: tuple[str, ...]

    def __str__(self) -> str:
        return (
            f"Unsupported schema_version: {self.schema_version!r}. "
            f"Supported: {list(self.supported)!r}"
        )


@dataclass(frozen=True)
class InvalidObjectError(TypeError):
    message: str

    def __str__(self) -> str:
        return self.message


# ---------------------------------------------------------------------
# Canonicalization + hashing
# ---------------------------------------------------------------------

def _canonical_json_bytes(obj: Any) -> bytes:
    """
    Deterministic canonical JSON bytes:
    - sort_keys ensures stable map ordering
    - separators removes whitespace
    - ensure_ascii=False preserves unicode deterministically in UTF-8
    """
    s = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return s.encode("utf-8")


def _blake3_id(data: bytes) -> str:
    return "blake3:" + blake3(data).hexdigest()


def _require_mapping(x: Any, *, what: str) -> Mapping[str, Any]:
    if not isinstance(x, Mapping):
        raise InvalidObjectError(f"{what} must be a Mapping[str, Any], got {type(x).__name__}")
    return x


def _require_schema_version(m: Mapping[str, Any], *, supported: set[str], what: str) -> str:
    sv = m.get("schema_version")
    if not isinstance(sv, str):
        raise InvalidObjectError(f"{what} missing required 'schema_version' (string)")
    if sv not in supported:
        raise UnsupportedSchemaVersionError(schema_version=sv, supported=tuple(sorted(supported)))
    return sv


# ---------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------

def derive_cut_descriptor_id(cut_descriptor: Mapping[str, Any]) -> str:
    """
    Deterministic ID for a CutDescriptor artifact.
    Uses the entire CutDescriptor mapping as authoritative material.
    """
    m = _require_mapping(cut_descriptor, what="cut_descriptor")
    _require_schema_version(m, supported=SUPPORTED_CUT_DESCRIPTOR_SCHEMA_VERSIONS, what="cut_descriptor")

    material = _canonical_json_bytes(m)
    return _blake3_id(material)


def derive_identity_object_id(identity_object: Mapping[str, Any]) -> str:
    """
    Deterministic ID for an IdentityObject artifact.
    Uses the entire IdentityObject mapping as authoritative material.
    """
    m = _require_mapping(identity_object, what="identity_object")
    _require_schema_version(m, supported=SUPPORTED_IDENTITY_OBJECT_SCHEMA_VERSIONS, what="identity_object")

    material = _canonical_json_bytes(m)
    return _blake3_id(material)
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c43db263-1b28-4e0d-9487-3295163f5948`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,220p' src/aletheia_forensis/quality/persist.py && \
echo "-----" && \
sed -n '1,240p' src/aletheia_forensis/evidence/persist.py && \
echo "-----" && \
sed -n '1,200p' src/aletheia_forensis/util/atomic_write.py && \
echo "-----" && \
sed -n '1,220p' src/aletheia_forensis/storage/atomic.py
from __future__ import annotations

from dataclasses import asdict, is_dataclass
from pathlib import Path
import json
import os
import tempfile
from typing import Any


class QualityPersistenceError(RuntimeError):
    """Base error for quality persistence failures."""


class QualityPersistenceSchemaError(QualityPersistenceError):
    """Raised when a QualityObject fails schema/structural validation."""


class QualityPersistenceDeterminismError(QualityPersistenceError):
    """Raised when deterministic ID recomputation does not match the object ID."""


class QualityPersistenceCollisionError(QualityPersistenceError):
    """Raised when write-once storage encounters a differing-bytes collision."""


def _id_to_filename(snapshot_or_object_id: str) -> str:
    """
    Encode IDs into filesystem-safe filenames.

    NOTE:
      - Artifact IDs remain unchanged inside JSON fields (quality_object_id, etc.).
      - Only filenames are encoded.
      - External filesystems (exFAT/NTFS-like) commonly disallow ':' in filenames.
    """
    return snapshot_or_object_id.replace(":", "_")


def _canonical_json_bytes(obj: Any) -> bytes:
    """
    Canonical JSON bytes for persistence.

    Preference order:
      1) obj.to_canonical_json() -> str   (preferred)
      2) obj.model_dump() (pydantic v2) / obj.dict() (pydantic v1)
      3) dataclasses.asdict(obj)
      4) obj.__dict__

    Canonicalization uses:
      - sort_keys=True
      - separators=(",", ":")
      - ensure_ascii=False
    """
    if hasattr(obj, "to_canonical_json"):
        s = obj.to_canonical_json()
        if not isinstance(s, str):
            raise QualityPersistenceSchemaError("to_canonical_json() must return str")
        return s.encode("utf-8")

    if hasattr(obj, "model_dump"):
        data = obj.model_dump()
    elif hasattr(obj, "dict"):
        data = obj.dict()
    elif is_dataclass(obj):
        data = asdict(obj)
    else:
        data = getattr(obj, "__dict__", None)
        if data is None:
            raise QualityPersistenceSchemaError("Cannot serialize object to JSON")

    s = json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return s.encode("utf-8")


def _recompute_quality_object_id(obj: Any) -> str:
    """
    Deterministic ID recomputation.

    Preference order:
      1) QualityObject.compute_id(obj) if present
      2) obj.compute_id() instance method if present

    Hard-fails if recomputation is not supported.
    """
    cls = obj.__class__
    if hasattr(cls, "compute_id") and callable(getattr(cls, "compute_id")):
        return cls.compute_id(obj)
    if hasattr(obj, "compute_id") and callable(getattr(obj, "compute_id")):
        return obj.compute_id()
    raise QualityPersistenceDeterminismError(
        "QualityObject does not support deterministic ID recomputation (compute_id missing)"
    )


def _optional_validate_quality_object(quality_object: Any) -> None:
    """
    Optional validation hook.

    If a repository exports validate_quality_object, call it.
    If not, persistence still proceeds and enforces determinism + write-once semantics.

    NOTE: This is intentionally permissive for dev harnesses.
    """
    try:
        import aletheia_forensis.quality.validate as v  # type: ignore

        fn = getattr(v, "validate_quality_object", None)
        if callable(fn):
            fn(quality_object)
    except (ModuleNotFoundError, ImportError):
        return


def persist_quality_object(*, root_evidence_dir: Path, quality_object: Any) -> Path:
    """
    Write-once / idempotent persistence for QualityObject artifacts.

    Storage:
      <root_evidence_dir>/objects/blake3/<encoded_quality_object_id>.json

    Rules:
      - If target does not exist: write atomically.
      - If target exists and bytes identical: idempotent success.
      - If target exists and bytes differ: collision -> HARD FAIL (structural).
    """
    try:
        _optional_validate_quality_object(quality_object)
    except Exception as e:  # pragma: no cover
        raise QualityPersistenceSchemaError(str(e)) from e

    if not hasattr(quality_object, "quality_object_id"):
        raise QualityPersistenceSchemaError("QualityObject missing quality_object_id")

    declared_id = getattr(quality_object, "quality_object_id")
    if not isinstance(declared_id, str) or not declared_id:
        raise QualityPersistenceSchemaError("QualityObject quality_object_id must be a non-empty str")

    recomputed_id = _recompute_quality_object_id(quality_object)
    if recomputed_id != declared_id:
        raise QualityPersistenceDeterminismError(
            f"QualityObject ID mismatch: declared={declared_id} recomputed={recomputed_id}"
        )

    objects_dir = root_evidence_dir / "objects" / "blake3"
    objects_dir.mkdir(parents=True, exist_ok=True)

    target_name = f"{_id_to_filename(declared_id)}.json"
    target_path = objects_dir / target_name

    payload_bytes = _canonical_json_bytes(quality_object)

    if target_path.exists():
        existing = target_path.read_bytes()
        if existing == payload_bytes:
            return target_path
        raise QualityPersistenceCollisionError(
            f"Write-once collision with differing bytes: {target_path}"
        )

    # Atomic write: mkstemp -> write -> fsync -> close -> replace
    fd: int | None = None
    tmp_name: str | None = None
    try:
        fd, tmp_name = tempfile.mkstemp(dir=objects_dir, prefix="tmpq_", suffix=".json")

        view = memoryview(payload_bytes)
        total = 0
        while total < len(view):
            n = os.write(fd, view[total:])
            if n <= 0:
                raise QualityPersistenceError("os.write() returned non-positive during persistence")
            total += n

        os.fsync(fd)
        os.close(fd)
        fd = None

        tmp_path = Path(tmp_name)
        if not tmp_path.exists():
            raise QualityPersistenceError(f"Atomic temp file vanished before replace: {tmp_path}")

        os.replace(tmp_path, target_path)
        return target_path
    except Exception:
        # Best-effort cleanup
        try:
            if fd is not None:
                os.close(fd)
        except Exception:
            pass
        try:
            if tmp_name is not None:
                p = Path(tmp_name)
                if p.exists():
                    p.unlink()
        except Exception:
            pass
        raise-----
sed: can't read src/aletheia_forensis/evidence/persist.py: No such file or directory
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `987698d1-fcd3-49b2-9657-b47c91d74146`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
set -euo pipefail; \
echo "=== quality/persist.py ===" && sed -n '1,260p' src/aletheia_forensis/quality/persist.py && \
echo && echo "=== util/atomic_write.py ===" && sed -n '1,260p' src/aletheia_forensis/util/atomic_write.py && \
echo && echo "=== storage/atomic.py ===" && sed -n '1,320p' src/aletheia_forensis/storage/atomic.py
=== quality/persist.py ===
from __future__ import annotations

from dataclasses import asdict, is_dataclass
from pathlib import Path
import json
import os
import tempfile
from typing import Any


class QualityPersistenceError(RuntimeError):
    """Base error for quality persistence failures."""


class QualityPersistenceSchemaError(QualityPersistenceError):
    """Raised when a QualityObject fails schema/structural validation."""


class QualityPersistenceDeterminismError(QualityPersistenceError):
    """Raised when deterministic ID recomputation does not match the object ID."""


class QualityPersistenceCollisionError(QualityPersistenceError):
    """Raised when write-once storage encounters a differing-bytes collision."""


def _id_to_filename(snapshot_or_object_id: str) -> str:
    """
    Encode IDs into filesystem-safe filenames.

    NOTE:
      - Artifact IDs remain unchanged inside JSON fields (quality_object_id, etc.).
      - Only filenames are encoded.
      - External filesystems (exFAT/NTFS-like) commonly disallow ':' in filenames.
    """
    return snapshot_or_object_id.replace(":", "_")


def _canonical_json_bytes(obj: Any) -> bytes:
    """
    Canonical JSON bytes for persistence.

    Preference order:
      1) obj.to_canonical_json() -> str   (preferred)
      2) obj.model_dump() (pydantic v2) / obj.dict() (pydantic v1)
      3) dataclasses.asdict(obj)
      4) obj.__dict__

    Canonicalization uses:
      - sort_keys=True
      - separators=(",", ":")
      - ensure_ascii=False
    """
    if hasattr(obj, "to_canonical_json"):
        s = obj.to_canonical_json()
        if not isinstance(s, str):
            raise QualityPersistenceSchemaError("to_canonical_json() must return str")
        return s.encode("utf-8")

    if hasattr(obj, "model_dump"):
        data = obj.model_dump()
    elif hasattr(obj, "dict"):
        data = obj.dict()
    elif is_dataclass(obj):
        data = asdict(obj)
    else:
        data = getattr(obj, "__dict__", None)
        if data is None:
            raise QualityPersistenceSchemaError("Cannot serialize object to JSON")

    s = json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return s.encode("utf-8")


def _recompute_quality_object_id(obj: Any) -> str:
    """
    Deterministic ID recomputation.

    Preference order:
      1) QualityObject.compute_id(obj) if present
      2) obj.compute_id() instance method if present

    Hard-fails if recomputation is not supported.
    """
    cls = obj.__class__
    if hasattr(cls, "compute_id") and callable(getattr(cls, "compute_id")):
        return cls.compute_id(obj)
    if hasattr(obj, "compute_id") and callable(getattr(obj, "compute_id")):
        return obj.compute_id()
    raise QualityPersistenceDeterminismError(
        "QualityObject does not support deterministic ID recomputation (compute_id missing)"
    )


def _optional_validate_quality_object(quality_object: Any) -> None:
    """
    Optional validation hook.

    If a repository exports validate_quality_object, call it.
    If not, persistence still proceeds and enforces determinism + write-once semantics.

    NOTE: This is intentionally permissive for dev harnesses.
    """
    try:
        import aletheia_forensis.quality.validate as v  # type: ignore

        fn = getattr(v, "validate_quality_object", None)
        if callable(fn):
            fn(quality_object)
    except (ModuleNotFoundError, ImportError):
        return


def persist_quality_object(*, root_evidence_dir: Path, quality_object: Any) -> Path:
    """
    Write-once / idempotent persistence for QualityObject artifacts.

    Storage:
      <root_evidence_dir>/objects/blake3/<encoded_quality_object_id>.json

    Rules:
      - If target does not exist: write atomically.
      - If target exists and bytes identical: idempotent success.
      - If target exists and bytes differ: collision -> HARD FAIL (structural).
    """
    try:
        _optional_validate_quality_object(quality_object)
    except Exception as e:  # pragma: no cover
        raise QualityPersistenceSchemaError(str(e)) from e

    if not hasattr(quality_object, "quality_object_id"):
        raise QualityPersistenceSchemaError("QualityObject missing quality_object_id")

    declared_id = getattr(quality_object, "quality_object_id")
    if not isinstance(declared_id, str) or not declared_id:
        raise QualityPersistenceSchemaError("QualityObject quality_object_id must be a non-empty str")

    recomputed_id = _recompute_quality_object_id(quality_object)
    if recomputed_id != declared_id:
        raise QualityPersistenceDeterminismError(
            f"QualityObject ID mismatch: declared={declared_id} recomputed={recomputed_id}"
        )

    objects_dir = root_evidence_dir / "objects" / "blake3"
    objects_dir.mkdir(parents=True, exist_ok=True)

    target_name = f"{_id_to_filename(declared_id)}.json"
    target_path = objects_dir / target_name

    payload_bytes = _canonical_json_bytes(quality_object)

    if target_path.exists():
        existing = target_path.read_bytes()
        if existing == payload_bytes:
            return target_path
        raise QualityPersistenceCollisionError(
            f"Write-once collision with differing bytes: {target_path}"
        )

    # Atomic write: mkstemp -> write -> fsync -> close -> replace
    fd: int | None = None
    tmp_name: str | None = None
    try:
        fd, tmp_name = tempfile.mkstemp(dir=objects_dir, prefix="tmpq_", suffix=".json")

        view = memoryview(payload_bytes)
        total = 0
        while total < len(view):
            n = os.write(fd, view[total:])
            if n <= 0:
                raise QualityPersistenceError("os.write() returned non-positive during persistence")
            total += n

        os.fsync(fd)
        os.close(fd)
        fd = None

        tmp_path = Path(tmp_name)
        if not tmp_path.exists():
            raise QualityPersistenceError(f"Atomic temp file vanished before replace: {tmp_path}")

        os.replace(tmp_path, target_path)
        return target_path
    except Exception:
        # Best-effort cleanup
        try:
            if fd is not None:
                os.close(fd)
        except Exception:
            pass
        try:
            if tmp_name is not None:
                p = Path(tmp_name)
                if p.exists():
                    p.unlink()
        except Exception:
            pass
        raise
=== util/atomic_write.py ===
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Mapping


def write_json_atomic(path: Path, obj: Mapping[str, Any], *, indent: int = 2) -> None:
    """
    Atomically write JSON to `path` (same-directory temp file + os.replace).

    Determinism note:
      - This does not canonicalize; callers should provide already-final objects.
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    tmp = path.with_name(path.name + ".tmp")
    data = json.dumps(obj, indent=indent, sort_keys=True) + "\n"

    with tmp.open("w", encoding="utf-8") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())

    os.replace(tmp, path)

=== storage/atomic.py ===
import os
import tempfile
from pathlib import Path

def atomic_write(path: Path, data: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        dir=str(path.parent),
        delete=False,
    ) as tmp:
        tmp.write(data)
        tmp.flush()
        os.fsync(tmp.fileno())
        tmp_path = Path(tmp.name)

    os.replace(tmp_path, path)

def atomic_write_bytes(path: Path, data: bytes) -> None:
    """
    Byte-exact atomic write.
    Used for canonical JSON artifacts that must not undergo re-encoding.
    """
    path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.NamedTemporaryFile(
        mode="wb",
        dir=str(path.parent),
        delete=False,
    ) as tmp:
        tmp.write(data)
        tmp.flush()
        os.fsync(tmp.fileno())
        tmp_path = Path(tmp.name)

    os.replace(tmp_path, path)
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `9686cedc-9bd1-4bfc-9440-b98c3ef6d4bc`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "persist_.*evidence|persist_evidence|persist_snapshot|write-once|objects/blake3|evidence_store" src/aletheia_forensis/evidence src/aletheia_forensis
src/aletheia_forensis/evidence/file_location_index.py
124:    evidence_store_root: Path,
127:    path = _object_path(evidence_store_root, index.file_location_index_id)

src/aletheia_forensis/dev_smoke.py
8:from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
10:from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
11:from aletheia_forensis.evidence.gap import EvidenceGap, persist_evidence_gap_immutable
17:    root_evidence_dir = project_root / "evidence_store"
42:    snap1 = persist_evidence_snapshot(
48:    snap2 = persist_evidence_snapshot(
65:    p1 = persist_evidence_object_immutable(evidence_store_root=root_evidence_dir, obj=ev_obj)
66:    p2 = persist_evidence_object_immutable(evidence_store_root=root_evidence_dir, obj=ev_obj)
75:    g1 = persist_evidence_gap_immutable(evidence_store_root=root_evidence_dir, gap=gap)
76:    g2 = persist_evidence_gap_immutable(evidence_store_root=root_evidence_dir, gap=gap)

src/aletheia_forensis/evidence/gap.py
73:def _gap_path(evidence_store_root: Path, gap_id: str) -> Path:
76:        evidence_store_root
84:def persist_evidence_gap_immutable(
86:    evidence_store_root: Path,
89:    path = _gap_path(evidence_store_root, gap.gap_id)

src/aletheia_forensis/evidence/location_index.py
121:def _object_path(evidence_store_root: Path, file_location_index_id: str) -> Path:
123:    return evidence_store_root / "location_index" / "blake3" / shard / f"{file_location_index_id}.json"
128:    evidence_store_root: Path,
137:    path = _object_path(evidence_store_root, idx_id)

src/aletheia_forensis/core/constants.py
6:EVIDENCE_STORE = PROJECT_ROOT / "evidence_store"

src/aletheia_forensis/evidence/object.py
110:def _object_path(evidence_store_root: Path, evidence_object_id: str) -> Path:
113:        evidence_store_root
121:def persist_evidence_object_immutable(
123:    evidence_store_root: Path,
126:    path = _object_path(evidence_store_root, obj.evidence_object_id)

src/aletheia_forensis/evidence/snapshot.py
166:def persist_evidence_snapshot(
176:    - created_utc write-once

src/aletheia_forensis/tests/test_quality_persist.py
44:    root = tmp_path / "evidence_store"
47:    p = persist_quality_object(root_evidence_dir=root, quality_object=qo)
62:    root = tmp_path / "evidence_store"
65:    p1 = persist_quality_object(root_evidence_dir=root, quality_object=qo)
66:    p2 = persist_quality_object(root_evidence_dir=root, quality_object=qo)
81:    root = tmp_path / "evidence_store"
86:    persist_quality_object(root_evidence_dir=root, quality_object=qo1)
88:        persist_quality_object(root_evidence_dir=root, quality_object=qo2)
112:    root = tmp_path / "evidence_store"
116:        persist_quality_object(root_evidence_dir=root, quality_object=qo)
131:    root = tmp_path / "evidence_store"
138:    p = persist_quality_object(root_evidence_dir=root, quality_object=qo)

src/aletheia_forensis/tests/test_correction_apply.py
36:    evidence_store = tmp_path / "evidence_store"
89:        evidence_store_root=evidence_store,
98:    evidence_store = tmp_path / "evidence_store"
151:        evidence_store_root=evidence_store,

src/aletheia_forensis/tests/test_evidence_snapshot_persist_min.py
4:from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
11:def test_persist_evidence_snapshot_idempotent_and_write_once():
23:        root = Path(td) / "evidence_store"
25:        r1 = persist_evidence_snapshot(
31:        r2 = persist_evidence_snapshot(

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_persist.py
26:    p1 = persist_correction_plan_immutable(evidence_store_root=tmp_path, correction_plan=plan)
30:    p2 = persist_correction_plan_immutable(evidence_store_root=tmp_path, correction_plan=plan)

src/aletheia_forensis/toolchain/persist.py
29:        evidence_store/objects/blake3/<toolchain_manifest_id>.json

src/aletheia_forensis/tests/test_file_location_index.py
23:        evidence_store_root=tmp_path,
39:        evidence_store_root=tmp_path,

src/aletheia_forensis/dev_diagnosis_test.py
16:from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
17:from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
527:    root_evidence_dir = project_root / "evidence_store"
566:    snap = persist_evidence_snapshot(
604:        persist_evidence_object_immutable(
605:            evidence_store_root=root_evidence_dir,
735:        evidence_store_root=root_evidence_dir,

src/aletheia_forensis/tests/test_evidence_object.py
3:from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
37:    p1 = persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)
38:    p2 = persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)

src/aletheia_forensis/tests/test_evidence_gap.py
3:from aletheia_forensis.evidence.gap import EvidenceGap, persist_evidence_gap_immutable
29:    p1 = persist_evidence_gap_immutable(evidence_store_root=tmp_path, gap=gap)
30:    p2 = persist_evidence_gap_immutable(evidence_store_root=tmp_path, gap=gap)

src/aletheia_forensis/tests/test_toolchain_manifest_persist.py
30:        root = Path(td) / "evidence_store"
31:        p1 = persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m)
32:        p2 = persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m)
50:        root = Path(td) / "evidence_store"
51:        persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m1)
53:            persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m2)

src/aletheia_forensis/tests/test_quality_snapshot_runner.py
10:    root = tmp_path / "evidence_store"
19:    def fake_persist_quality_object(*, root_evidence_dir, quality_object):

src/aletheia_forensis/quality/persist.py
24:    """Raised when write-once storage encounters a differing-bytes collision."""
100:    If not, persistence still proceeds and enforces determinism + write-once semantics.
114:def persist_quality_object(*, root_evidence_dir: Path, quality_object: Any) -> Path:
119:      <root_evidence_dir>/objects/blake3/<encoded_quality_object_id>.json

src/aletheia_forensis/runners/correction_dry_run.py
13:    plans_root = repo_root / "evidence_store" / "plans" / "correction_plans" / "blake3"
37:    out_dir = repo_root / "evidence_store" / "reports" / "correction_dry_run" / "blake3"

src/aletheia_forensis/runners/quality_snapshot.py
94:        p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)
118:    return repo_root / "evidence_store" / "snapshots" / "blake3" / f"blake3_{hexv}.json"
122:    root = repo_root / "evidence_store" / "objects" / "blake3"
137:    ap.add_argument("--repo-root", required=True, help="Repo root containing config/ and evidence_store/")

src/aletheia_forensis/runners/correction_apply.py
68:def _operator_reports_dir(evidence_store_root: Path) -> Path:
69:    return evidence_store_root / "operator_reports"
74:    evidence_store_root: Path,
78:    out_dir = _operator_reports_dir(evidence_store_root)
161:    evidence_store_root: Path,
176:    - Emits an immutable OperatorCorrectionApplyReport to evidence_store_root/operator_reports
204:            evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id
314:        evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id

src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
109:    objects_root = repo_root / "evidence_store" / "objects" / "blake3"

src/aletheia_forensis/runners/correction_plan_snapshot.py
12:def _plans_root(evidence_store_root: Path) -> Path:
13:    return evidence_store_root / "plans" / "correction_plans" / "blake3"
24:    evidence_store_root: Path,
30:    out_dir = _plans_root(evidence_store_root)
40:    evidence_store_root: Path,
43:    path = _plans_root(evidence_store_root) / f"{plan_id.replace(':', '_')}.json"

src/aletheia_forensis/runners/operator_reports.py
26:    evidence_store_root: Path,
31:      <evidence_store_root>/operator_reports/<doctor_report_id>.json
41:    out_dir = evidence_store_root / "operator_reports"

src/aletheia_forensis/dev_file_location_index.py
116:def _try_persist(*, evidence_store_root: Path, idx: FileLocationIndex) -> Optional[Path]:
127:        "evidence_store_root": evidence_store_root,
128:        "root_evidence_dir": evidence_store_root,
129:        "root": evidence_store_root,
130:        "evidence_root": evidence_store_root,
149:    evidence_store_root = args.evidence_store_root
168:    out_path = _try_persist(evidence_store_root=evidence_store_root, idx=idx)

src/aletheia_forensis/evidence/file_location_index.py
124:    evidence_store_root: Path,
127:    path = _object_path(evidence_store_root, index.file_location_index_id)

src/aletheia_forensis/operator/tests/test_operator_doctor_report_persist.py
49:    evidence_root = tmp_path / "evidence_store"
54:    out_path = persist_doctor_report(evidence_store_root=evidence_root, report=built)
72:    evidence_root = tmp_path / "evidence_store"
103:    out_path = persist_doctor_report(evidence_store_root=evidence_root, report=built_2)

src/aletheia_forensis/evidence/object.py
110:def _object_path(evidence_store_root: Path, evidence_object_id: str) -> Path:
113:        evidence_store_root
121:def persist_evidence_object_immutable(
123:    evidence_store_root: Path,
126:    path = _object_path(evidence_store_root, obj.evidence_object_id)

src/aletheia_forensis/dupe_mislabel/persist.py
22:def correction_plan_path(evidence_store_root: Path, plan_id: str) -> Path:
24:        evidence_store_root
34:    evidence_store_root: Path,
49:    out_path = correction_plan_path(evidence_store_root, plan_id)

src/aletheia_forensis/evidence/snapshot.py
166:def persist_evidence_snapshot(
176:    - created_utc write-once

src/aletheia_forensis/evidence/location_index.py
121:def _object_path(evidence_store_root: Path, file_location_index_id: str) -> Path:
123:    return evidence_store_root / "location_index" / "blake3" / shard / f"{file_location_index_id}.json"
128:    evidence_store_root: Path,
137:    path = _object_path(evidence_store_root, idx_id)

src/aletheia_forensis/evidence/gap.py
73:def _gap_path(evidence_store_root: Path, gap_id: str) -> Path:
76:        evidence_store_root
84:def persist_evidence_gap_immutable(
86:    evidence_store_root: Path,
89:    path = _gap_path(evidence_store_root, gap.gap_id)
(deck@steamdeck aletheia-forensis)$ 

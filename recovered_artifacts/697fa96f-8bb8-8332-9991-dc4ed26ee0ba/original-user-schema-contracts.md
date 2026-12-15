## Original message d2914723-d571-4942-a408-e7dee1ec5087

{
  "$id": "CatalogOutputSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "archive",
    "unresolved"
  ],
  "properties": {
    "schema_version": {
      "const": "CatalogOutputSchema:1"
    },
    "evidence_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "policy_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "archive": {
      "$ref": "ArchiveListSchema:1"
    },
    "unresolved": {
      "$ref": "UnresolvedListSchema:1"
    },
    "metadata": {
      "type": "object",
      "additionalProperties": true
    }
  }
}

---

## Original message 489c6992-bfe7-4440-a507-2e3a45d24d34

{
  "$id": "ArchiveListSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "rows"
  ],
  "properties": {
    "schema_version": {
      "const": "ArchiveListSchema:1"
    },
    "evidence_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "policy_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "rows": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "identity_object_id",
          "evidence_snapshot_id",
          "policy_snapshot_id"
        ],
        "properties": {
          "identity_object_id": {
            "type": "string",
            "minLength": 1
          },
          "quality_object_id": {
            "type": ["string", "null"],
            "minLength": 1
          },
          "rendered_name": {
            "type": ["string", "null"],
            "minLength": 1
          },
          "evidence_snapshot_id": {
            "type": "string",
            "minLength": 1
          },
          "policy_snapshot_id": {
            "type": "string",
            "minLength": 1
          },
          "metadata": {
            "type": "object",
            "additionalProperties": true
          }
        }
      }
    }
  }
}

---

## Original message d000e066-fa3d-49cc-aa19-883ea6827000

{
  "$id": "UnresolvedListSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "rows"
  ],
  "properties": {
    "schema_version": {
      "const": "UnresolvedListSchema:1"
    },
    "evidence_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "policy_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "rows": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "stop_state",
          "reason_codes",
          "evidence_snapshot_id",
          "policy_snapshot_id"
        ],
        "properties": {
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
          "reason_codes": {
            "type": "array",
            "minItems": 1,
            "items": {
              "type": "string",
              "minLength": 1
            }
          },
          "related_object_ids": {
            "type": "array",
            "items": {
              "type": "string",
              "minLength": 1
            }
          },
          "evidence_snapshot_id": {
            "type": "string",
            "minLength": 1
          },
          "policy_snapshot_id": {
            "type": "string",
            "minLength": 1
          }
        }
      }
    }
  }
}

---

## Original message 46495168-d03d-4c34-a126-c9ac8d2c78fb

{
  "$id": "ArchiveEntrySchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "identity_object_id"
  ],
  "properties": {
    "schema_version": {
      "const": "ArchiveEntrySchema:1"
    },
    "evidence_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "policy_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "identity_object_id": {
      "type": "string",
      "minLength": 1
    },
    "quality_object_id": {
      "type": ["string", "null"],
      "minLength": 1
    },
    "rendered_name": {
      "type": ["string", "null"],
      "minLength": 1
    },
    "naming_template_id": {
      "type": ["string", "null"],
      "minLength": 1
    },
    "naming_profile_id": {
      "type": ["string", "null"],
      "minLength": 1
    },
    "metadata": {
      "type": "object",
      "additionalProperties": true
    },
    "archive_entry_id": {
      "type": "string",
      "minLength": 1
    }
  }
}

---

## Original message 64ee91e8-40f9-4d9b-bf58-920011749783

{
  "$id": "UnresolvedItemEntrySchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "stop_state",
    "reason_codes"
  ],
  "properties": {
    "schema_version": {
      "const": "UnresolvedItemEntrySchema:1"
    },
    "evidence_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "policy_snapshot_id": {
      "type": "string",
      "minLength": 1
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
    "reason_codes": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "string",
        "minLength": 1
      }
    },
    "related_object_ids": {
      "type": "array",
      "items": {
        "type": "string",
        "minLength": 1
      }
    },
    "unresolved_item_entry_id": {
      "type": "string",
      "minLength": 1
    }
  }
}
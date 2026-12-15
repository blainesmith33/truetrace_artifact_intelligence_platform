# 2a–2b historical schema comparison

2a payload 38 and 2b payload 43 parsed as JSON, not meta-schema validated. User-supplied 2b schema parses: true. Original user bytes retained even if invalid. Structural differences below; no canonical promotion.

```json
[
  {
    "path": "/properties/identity_components/properties/cut_descriptor_id/oneOf",
    "earlier": [
      {
        "type": "string"
      },
      {
        "type": "string",
        "enum": [
          "UNKNOWN"
        ]
      }
    ],
    "later": [
      {
        "type": "string",
        "not": {
          "enum": [
            "UNKNOWN"
          ]
        }
      },
      {
        "type": "string",
        "enum": [
          "UNKNOWN"
        ]
      }
    ]
  }
]
```

The locked status declaration at the end of 2b describes a design/specification chat and future 2b implementation, despite being present in the implementation conversation. Preserve this provenance inconsistency; do not silently relocate or rewrite the declaration.

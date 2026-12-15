# Subsystem 1a — Artifact-Level Reconciliation Record

Source conversation: `1a. Evidence & Fingerprinting Engine` (`6975013f-4e2c-8331-ab44-f6beae8ed7b1`).

## Raw extraction results
- Visible fenced payloads: 178.
- Languages: 92 Bash, 58 unspecified, 15 JSON, 11 Python, 2 text.
- Nearby file/path hints: 40.
- Explicit complete-file / full-replacement instruction detected: 0.
- Limited credential-pattern scan of extracted fenced bodies: zero matches.

## Artifact families represented
- EvidenceObject and EvidenceSnapshot examples.
- Artifact locator and citation structures.
- Authority-level and advisory-only field examples.
- Normalization rules for raw versus normalized values.
- Command Signature examples for extractor/tool invocation.
- Decode policy identifier and EvidenceObject integration examples.
- Snapshot signing example using Ed25519.
- Schema versioning, field deprecation, and migration/lineage examples.
- Filesystem layout and evidence-store structure.

## Important version evolution
The conversation contains illustrative EvidenceObject shapes at versions 1.0, 1.1 and 1.2. It also introduces schema evolution rules, content-addressed domain/version separation, immutable migration via new evidence, and optional snapshot-signing fields. These examples must not be flattened into one schema or treated as complete JSON Schema files.

## Reconciliation disposition
- No full standalone source file was confidently extracted from 1a because the code fences are examples, commands, or partial snippets rather than explicitly complete file payloads.
- The 1a design excerpts and raw fenced-payload file preserve these examples and their source message IDs.
- The exact authoritative EvidenceObject/EvidenceSnapshot schemas and implementations must be reconciled with 1b/1c and later schema files.
- Preserve the v1.0/v1.1/v1.2 examples as separate historical evidence; do not silently promote the latest-looking example to canonical.

## Remaining
1. Extract non-fenced normative prose and decision statements into a versioned specification artifact.
2. Compare all EvidenceObject, EvidenceSnapshot, artifact locator and signature examples against 1b/1c schemas.
3. Recover any actual schema/source files from later conversations and original working tree.
4. Identify which fields were accepted as locks versus assistant proposals or examples.

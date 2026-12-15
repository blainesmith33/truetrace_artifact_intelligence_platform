# Historical standalone artifact — src/aletheia_forensis/identity/README.md

Conversation: 1c (697e207d-a7ec-8331-aa1e-dbd5619a19d1)
Raw JSON message ID: a997cf3c-bbca-426e-af07-e6a695452e4c
Payload ordinal: 42
Original path: src/aletheia_forensis/identity/README.md
Disposition: Subsystem 2 scope/invariants handoff stub.

Preserved as historical source. Not executed or declared current canonical implementation.

# Subsystem 2 — Identity Resolution & Cut Logic

PURPOSE
-------
Determine whether multiple EvidenceObjects refer to the same underlying
work (movie / cut / edition), using ONLY authoritative evidence.

INVARIANTS (LOCKED)
------------------
- Inputs:
  - EvidenceObjects (authoritative)
  - EvidenceSnapshots (authoritative)
  - PolicySnapshots (authoritative)

- MUST NOT:
  - Read files
  - Extract metadata
  - Re-hash bytes
  - Use filenames, paths, tags, or container metadata
  - Use advisory or probabilistic data

- Determinism:
  - All outputs MUST be reproducible given identical inputs
  - All artifacts bind to evidence_snapshot_id + policy_snapshot_id

- Stop-State Algebra:
  - Exactly one of:
    RESOLVED | UNKNOWN | UNKNOWN_PENDING | BLOCKED_HUMAN | CONFLICT | HALT_CONFLICT | HALT_STRUCTURAL

OUTPUTS (PLANNED)
-----------------
- IdentityObject
- CutObject (if applicable)
- Conflict records (if applicable)

STATUS
------
Scaffolding only. No implementation yet.

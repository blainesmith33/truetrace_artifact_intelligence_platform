## CHAT PHASE DECLARATION

**HAND-OFF ONLY**

---

## ALWAYS-INCLUDED CONTEXT

### PROJECT CHARTER (VERBATIM)

UNKNOWN  
*(No authoritative Project Charter text was pasted in this chat. This is explicitly pinned as UNKNOWN and must be pasted verbatim at the top of Chat 9h before any execution.)*

---

### MISSION STATEMENT (VERBATIM)

> **To create AI-powered systems that operate, adapt, and improve complex real-world infrastructure under strict human approval and oversight.**

---

## GOVERNANCE STATUS

**Governance artifacts:** LOCKED

### Immutable decisions (AUTHORITATIVE)

- Determinism envelope is mandatory for all authoritative artifacts.
- EvidenceObjects are **header-only**, immutable, schema-validated, and snapshot-bound.
- QualityObjects are immutable, deterministic, and persisted via write-once semantics.
- Advisory outputs are non-authoritative and may not influence decisions.
- Schema version enforcement is strict; unsupported versions hard-fail.
- Stop-state algebra is fixed and shared across subsystems.
- Descriptive data must never override authoritative data.

### Explicitly forbidden changes

- Introducing new stop-states or aliases.
- Allowing advisory data to affect identity, quality, or resolution.
- Mutating persisted EvidenceObjects or QualityObjects.
- Relaxing schema validation or determinism checks.
- Inferring repository structure without a tree snapshot.

---

## AUTHORITY BOUNDARIES

### This chat MAY:
- Execute dev harnesses against provided media paths.
- Generate new **derived** policy snapshots via authoritative stores.
- Run quality snapshots using explicit EvidenceObjects and PolicySnapshots.
- Persist QualityObjects deterministically.

### This chat MAY NOT:
- Modify locked schemas or governance rules.
- Assume missing policy fields implicitly.
- Bypass persistence or determinism checks.
- Proceed without an explicit repository snapshot when required.

---

## CURRENT AUTHORITATIVE STATE (CAPTURED)

### Repository
- Path:  
  `/home/deck/ai-computer-diagnostician/aletheia-forensis`
- Tests: **pytest passes 100%**
- Subsystems 1–8 implemented and locked.
- Quality subsystem schemas, persistence, and determinism enforced.

### Evidence / Diagnosis Test
- Media root:  
  `/run/media/deck/20 TB/diagnosis_test`
- `dev_diagnosis_test` executed successfully.
- Evidence snapshot ID:  
  `blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954`
- Findings:
  - POSSIBLE_EPISODIC_CONTENT
  - POSSIBLE_SAME_RUNTIME
- EvidenceObjects generated **do not** include `primary_video_stream` / `primary_audio_stream` fields (by design; header-only).

### Quality / EC State
- `quality/ec.py` now:
  - Expects `policy.ec_penalties` to exist.
  - Applies penalties deterministically.
  - Exposes `penalties_applied` as structured records.
- All EC unit tests now **pass**.
- QualityObject persistence requires deterministic ID recomputation; implementation is correct.

### Policy Snapshots
- Original policy snapshot lacked `policy.ec_penalties`.
- A **derived policy snapshot** was successfully persisted with:
  - `policy.ec_penalties: {}`
- New policy snapshot ID:
  - `blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34`
- File located under:
  - `config/policies/snapshots/blake3/`

### Blocking Condition (CURRENT)
- `run_quality_snapshot` **must** be invoked with the **derived policy snapshot**, not the original one.
- No other structural blockers are present.

---

## EXPLICIT UNKNOWNS (PINNED)

- **Project Charter text** — UNKNOWN (must be pasted verbatim in 9h).
- Whether EC penalties will remain empty or be populated with real weights — UNKNOWN.
- Whether EvidenceObject schema will ever be extended beyond header-only — UNKNOWN (currently forbidden).

---

## HAND-OFF INTENT FOR CHAT 9h

Chat **9h** is a **CONTINUATION** of dev-harness execution and quality snapshot validation, **not** a design chat and **not** an audit.

The very next expected action in 9h is to:
- Re-run `run_quality_snapshot` using the **derived policy snapshot** and existing EvidenceObjects.

No other work is implied.

---

HAND-OFF COMPLETE — AWAITING APPROVAL

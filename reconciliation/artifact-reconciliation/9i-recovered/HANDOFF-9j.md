# OPERATING CONTRACT & HAND-OFF TEMPLATE — MASTER v5

**STATUS:** CROSS-PROJECT AUTHORITATIVE TEMPLATE  
**CHAT PHASE:** **HAND-OFF ONLY**

This output is **state capture only**.  
No completion is implied.

---

## CORE PRINCIPLE

A hand-off is a **CONTINUATION CHECKPOINT — NEVER COMPLETION**.

If ambiguity exists → **Default to continuation**.  
Nothing below asserts “done”.

---

## ALWAYS-INCLUDED CONTEXT

### PROJECT CHARTER (VERBATIM)

**UNKNOWN**

> The authoritative Project Charter text is not present in this chat transcript.  
> Per governance rules, it must be pasted verbatim at the top of the next chat before any work proceeds.

---

### MISSION STATEMENT (VERBATIM)

> **“To create AI-powered systems that operate, adapt, and improve complex real-world infrastructure under strict human approval and oversight.”**

---

## GOVERNANCE STATUS

**Governance artifacts:** **LOCKED**

### Immutable decisions (LOCKED)

- Determinism envelope is mandatory for all artifacts.
- EvidenceObjects are authoritative only when schema-valid and snapshot-bound.
- QualityObjects are **non-authoritative** and may not drive correction actions.
- CorrectionPlans must reference **real target_file_ids** derived from EvidenceObjects.
- Safety Dry-Run Reports must conform to `SafetyDryRunReportSchema:1`.
- Stop-state algebra is fixed:
  `RESOLVED | UNKNOWN | UNKNOWN_PENDING | BLOCKED_HUMAN | CONFLICT | HALT_CONFLICT | HALT_STRUCTURAL`.

### Explicitly forbidden changes

- Introducing new stop states.
- Using QualityObjects as a proxy for EvidenceObjects.
- Executing or approving corrections without Safety dry-run validation.
- Assuming repository structure without a fresh tree snapshot.

---

## AUTHORITY BOUNDARIES

### This chat MAY

- Capture state
- Declare UNKNOWNs
- Define continuation readiness

### This chat MAY NOT

- Implement code
- Modify files
- Infer repository structure
- Advance execution

If unclear → **STOP**

---

## CURRENT AUTHORITATIVE STATE (CAPTURED)

### Evidence Snapshot

- **evidence_snapshot_id:**  
  `blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954`

### EvidenceObject (confirmed authoritative)

- **schema_version:** `1.0`
- **object_type:** `EvidenceObject`
- **evidence_object_id:**  
  `blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811`
- **file_hash (authoritative file id):**  
  `blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f`
- **file_id:** `NULL`
- **path:** `NULL`
- **location on disk:**  
  `evidence_store/objects/blake3/bl/blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811.json`

### Critical Structural Finding (AUTHORITATIVE)

- EvidenceObjects are **sharded** under subdirectories (`bl/`) and are **not discoverable** via a flat glob.
- Previous dupe/mislabel runners failed because they only scanned:
  ```
  evidence_store/objects/blake3/*.json
  ```
  instead of recursively scanning.

---

## DESCRIPTIVE (NON-AUTHORITATIVE) CONTEXT

- All QualityObjects for this snapshot exist and are schema-valid.
- QualityObjects reference EvidenceObject IDs correctly.
- CorrectionPlans and Safety Dry-Run Reports were successfully generated **only** after manual intervention.
- Current CorrectionPlans still use a **dummy zero target_file_id**, which correctly blocks approval.

---

## EXPLICIT UNKNOWNS (PINNED)

- Full Project Charter text (verbatim)
- Whether dupe/mislabel logic should:
  - operate **directly on EvidenceObjects**, or
  - derive duplicates via Identity / Cut logic first
- Whether file path resolution is expected at EvidenceObject creation time or later

---

## REPOSITORY STATE GATE (MANDATORY FOR NEXT CHAT)

Before **any** implementation:

**Assistant MUST request and receive** a fresh repository snapshot.

**Required wording (verbatim):**

> Please provide the current repository tree for:  
> `/home/deck/ai-computer-diagnostician/aletheia-forensis`  
>  
> Use:  
> `tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis`

Rules enforced:

- No inferred structure
- No reuse of prior trees
- Partial tree → STOP

---

## CONTINUATION SIGNAL

A solitary period:

```
.
```

Means:

- Proceed with **exactly one** next runnable step
- No confirmation required
- Then STOP

---

## FINAL STATE

This hand-off captures:

- Authoritative evidence structure
- Root cause of previous runner failures
- Exact readiness point for continuation

No work remains implied.  
No completion is declared.

---

**HAND-OFF COMPLETE — AWAITING APPROVAL**

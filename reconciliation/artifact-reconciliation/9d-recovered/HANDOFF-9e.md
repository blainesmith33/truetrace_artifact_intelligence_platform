### PROJECT CHARTER (AUTHORITATIVE — ALWAYS IN FORCE)

Aletheia Forensis is a forensic-quality system for determining truth, correctness, and quality within a personal media library.

Core principles:
- Truth derives from **file bytes**, not names or paths
- All outputs are **deterministic and snapshot-bound**
- Advisory / diagnostic output is **non-authoritative**
- No silent actions; all actions require governance
- Accuracy, determinism, and human accountability override convenience

---

### CORE GOVERNANCE (LOCKED)

- **Authoritative vs Descriptive Data**
  - Authoritative: file bytes, hashes, snapshots, artifact IDs
  - Descriptive: filenames, folder paths, labels
  - Descriptive data MUST NOT influence decisions

- **Determinism Envelope**
  Outputs are deterministic iff all of the following are identical:
  - file_hash / file_bytes
  - extractor_binary_hash
  - extractor_config_hash
  - schema_version
  - policy_snapshot_id
  - evidence_snapshot_id
  - toolchain_manifest_id
  - model_hash (if any)
  - advisory_retrieval_set_id (if any)

- **Snapshot Binding**
  Every artifact references immutable:
  - evidence_snapshot_id
  - policy_snapshot_id

- **Stop-State Algebra (Authoritative Set)**
  RESOLVED  
  UNKNOWN  
  UNKNOWN_PENDING  
  BLOCKED_HUMAN  
  CONFLICT  
  HALT_CONFLICT  
  HALT_STRUCTURAL  

- **Advisory / Diagnostic Non-Authority**
  Diagnostic findings explain only.
  They MUST NOT assert identity or trigger actions.

---

### SUBSYSTEM 9 — OPERATOR / LIBRARY DOCTOR (STATUS)

**Design:** COMPLETE & LOCKED  
**Implementation:** IN PROGRESS  
**Current Phase:** HARDENING + LIVE TESTING

Subsystem 9:
- Consumes fully locked forensic core
- Produces **DoctorReport** artifacts (non-authoritative)
- IO-free doctor logic
- Deterministic, snapshot-bound
- Executes **no actions**

---

### CURRENT FILE OF INTEREST (AUTHORITATIVE)

**File:**  
`src/aletheia_forensis/dev_diagnosis_test.py`

**Purpose:**  
Developer harness for live filesystem diagnosis:
- Persists PolicySnapshot
- Persists EvidenceSnapshot
- Persists immutable EvidenceObjects
- Runs IO-free operator doctor
- Persists DoctorReport
- Reloads and schema-validates DoctorReport
- Asserts expected finding codes deterministically

This file **replaced** `dev_movies_test.py`.

---

### CURRENT IMPLEMENTED DIAGNOSTIC FINDINGS

1. **DUPLICATE_CONTENT**
   - Authoritative: identical file_hash
   - stop_state: BLOCKED_HUMAN

2. **POSSIBLE_SAME_RUNTIME**
   - Authoritative-derived: ffprobe runtime bucketing
   - Requires >1 distinct file_hash in same bucket
   - stop_state: UNKNOWN_PENDING

3. **POSSIBLE_EPISODIC_CONTENT**
   - Authoritative-derived ONLY (ffprobe)
   - Triggers via **any** of:
     - Explicit episodic tags (season / episode markers)
     - Chapter structure heuristic
     - Duration clustering **≥3 files** within 5% tolerance
     - Weak single-file episode window (diagnostic-only, e.g. ~44 min)
   - stop_state: UNKNOWN
   - Does NOT assert identity

4. **NO_ISSUES_DETECTED**
   - Baseline finding (schema-required)
   - stop_state: RESOLVED
   - Used only when no other findings exist

---

### HARDENING DECISIONS (IMPORTANT)

- Episodic duration **cluster** requires **≥3 files**  
  (prevents two-version movie false positives)
- Weak single-file duration window is **diagnostic-only**
- All episodic logic is explicitly **non-authoritative**
- Schema contract enforced: findings must be non-empty

---

### CURRENT TEST STATE (IN PROGRESS)

**Canonical test root going forward:**
```
/run/media/deck/20 TB/diagnosis_test/
```

**User is currently running:**
```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
```

**Expected behavior (example):**
- Adjustment Bureau duplicates → POSSIBLE_SAME_RUNTIME
- BONES episode (~44 min) → POSSIBLE_EPISODIC_CONTENT
- Deterministic verification passes

**Next chat should:**
- Accept pasted runtime output
- Verify findings vs expected
- Proceed with next hardening step
- ONE STEP AT A TIME
- NO EXPANSIVE RESPONSES
- FULL-FILE REPLACEMENTS ONLY WHEN REQUESTED

---

### STRICT CONTINUATION RULES

- This is a CONTINUATION, not a new topic
- No re-asking for files already produced in prior messages
- No speculative redesign
- No verbosity
- Ask only if something is ambiguous
- Treat dev_diagnosis_test.py as authoritative proof harness

---

**END HAND-OFF — SUBSYSTEM 9e**

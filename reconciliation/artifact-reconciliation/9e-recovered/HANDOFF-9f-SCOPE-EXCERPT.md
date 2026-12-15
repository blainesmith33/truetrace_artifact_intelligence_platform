ACTIVE PROBLEM STATEMENT (Chat 9f objective)

Current behavior
- Subsystem 9 currently produces diagnostics (DoctorReport) but does **not**:
  - propose a structured correction plan (rename/move/quarantine/delete) under Safety schemas
  - produce an archive listing output for the scanned library
  - rank duplicates by quality and propose “best keep” vs discard
  - provide an interactive human approval loop

What “done” means for Subsystem 9 (implementation target)
- A **single operator CLI** that can:
  1) scan a library root → persist evidence snapshot + objects (already in dev harness form)
  2) run diagnostics + identity/dupe/quality pipeline → persist artifacts
  3) emit **Plan + ApprovalRequest** describing proposed filesystem edits
  4) support `--dry-run` producing DryRunReport without touching media
  5) support `--apply` that requires an ApprovalRecord (explicit human authorization) before any mutation
  6) persist all outputs in `evidence_store/` deterministically

Design clarification (important)
- The **UX interactivity** (chat-like interaction, browsing, selection UI) is primarily Subsystem **10a**.
- Subsystem **9** should still provide a correct, safe, deterministic **command-line approval loop** (non-UI) because it is the execution backbone.

---

DESCRIPTIVE (NON-AUTHORITATIVE)

What happened in 9e (why you saw “nothing happened”)
- The only working piece you exercised was `dev_diagnosis_test.py`, which **only diagnoses** and writes `DoctorReport`.  
- The `fix_operator.py` you showed was a placeholder script that:
  - had no hashing/identity/quality logic
  - had no Safety Plan/Approval gating
  - did not integrate with existing subsystems
  - therefore it was correctly treated as unsafe and you disabled it.

Why Subsystem 9 isn’t “wasted time”
- The evidence snapshot/object persistence, operator report scaffolding, and safety/termination subsystems in-tree are reusable.
- What’s missing is the **Plan/Approval/Apply pipeline** that bridges detection → proposed edits → human approval → execution.

UNKNOWN entries (must be pasted into 9f)
- Full Aletheia Forensis Project Charter text (verbatim, locked).
- The locked “Subsystem 9” charter/scope text as originally defined (if you have it). If not, Chat 9f must treat scope as UNKNOWN and pin it explicitly.

---



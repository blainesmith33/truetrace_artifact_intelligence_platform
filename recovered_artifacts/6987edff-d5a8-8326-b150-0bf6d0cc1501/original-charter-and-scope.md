# Original user-supplied charter and continuation scope

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9f. AI Operator _ Library Doctor_6987edff-d5a8-8326-b150-0bf6d0cc1501.raw.json` (blob `d778f0ae8f338e553075acd2a36af971ea54748f`); Markdown blob `2d97cc609027de25fa63279558e32ae89eb0c6b3`. Historical evidence only, not new authorization or runtime certification.

## Source user message `c912ce35-eeb5-442d-b876-59cd33d6b036`

PROJECT CHARTER — AUTHORITATIVE (LOCKED)
Project Name

Aletheia Forensis

System Descriptor

Forensic Media Truth, Quality, and Correction System

Charter Statement

Aletheia Forensis is a forensic-grade system designed to determine the truth, quality, and correctness of a personal media library, and to safely remediate errors under explicit human control.

The system exists to:

determine what each media file actually contains, independent of filenames or folder structure

detect and explain mislabels, duplicates, conflicts, and inferior versions

rank versions by objective, evidence-based quality metrics

produce deterministic, auditable correction plans

apply approved corrections in a controlled, reversible, and explainable manner

Aletheia Forensis is not a media manager, not a heuristic cleaner, and not an autonomous agent.
It is a forensic instrument governed by strict rules of evidence, determinism, and human authority.

Core Principles

The system is chartered to prioritize:

truth over convenience

evidence over metadata

determinism over heuristics

auditability over automation

human authority over AI autonomy

Authority & Execution

The system may analyze, explain, and propose actions autonomously

The system may NOT execute any filesystem or library modifications without:

explicit human approval

full policy validation

deterministic binding to evidence and toolchain state

All execution must be:

reversible where possible

logged immutably

attributable to a specific approval decision

Trust Boundary

Aletheia Forensis is designed so that:

no silent decisions are possible

no destructive action is implicit

no result exists without traceable evidence

no correction occurs without accountability

The system must remain suitable for forensic review, regulatory scrutiny, and high-trust environments, including but not limited to large personal archives, institutional collections, and compliance-sensitive contexts.

This charter explicitly requires an Operator / Library Doctor role:

analyze → diagnose → propose → approve → correct

Anything that stops short of correction is incomplete relative to this charter.

AUTHORITATIVE (LOCKED)
UNIVERSAL OPERATING CONTRACT & HAND-OFF TEMPLATE — MASTER v5
ACKNOWLEDGEMENT GATE (SATISFIED)


I acknowledge: contract, always-included context, repository gate, command-first rule, step discipline, hand-off ≠ completion, continuation signal (“.”).


This is: HAND-OFF ONLY (continuation checkpoint for Chat 9f). No implementation work in this message.



PROJECT CHARTER (VERBATIM)
UNKNOWN — NOT PRESENT IN THIS CHAT LOG.
(You must paste the locked Aletheia Forensis Project Charter verbatim at the top of Chat 9f.)
MISSION STATEMENT (VERBATIM)
To create AI-powered systems that operate, adapt, and improve complex real-world infrastructure under strict human approval and oversight.
GOVERNANCE STATUS


Governance artifacts: LOCKED (global governance hardening is in force across subsystems).


Full-file replacement policy: ENFORCED (you do not do manual edits; assistant outputs runnable commands that fully write files).


Immutable decisions (global, enforced across all subsystems)


Authoritative vs descriptive separation: filenames/paths/metadata are descriptive only; decisions come from authoritative evidence objects.


Determinism envelope binding: file_hash/file_bytes, extractor hashes, schema_version, policy_snapshot_id, evidence_snapshot_id, model_hash(if any), advisory_retrieval_set_id(if referenced) → any change = new artifacts.


Schema compatibility: unsupported schema versions hard-fail.


Stop-state algebra: RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT, HALT_CONFLICT, HALT_STRUCTURAL only. No custom states.


Advisory non-authority: advisory output cannot drive decisions/stop-states.


Toolchain manifest id binding required in artifacts where applicable.


Explicitly forbidden changes


Any “auto-fix” that mutates user files without emitting a Safety Plan + explicit human approval gate.


Any bypass of Subsystem 6 termination governance (“run_library” is narrow by design and cannot return intermediate results).


AUTHORITY BOUNDARIES (Chat 9f scope)
This chat MAY


Implement/repair Subsystem 9 “Operator / Library Doctor” to produce:


deterministic scan outputs (diagnostics + proposals)


a Safety Plan artifact describing filesystem mutations (renames/moves/quarantine/deletes) as proposed actions


a dry-run report + approval request path


an “apply plan” path that requires explicit approval records




Integrate with existing modules already present in repo (operator/, safety/, evidence/, dupe_mislabel/, quality/, archive/, termination/).


This chat MAY NOT


Create a random standalone fixer script that directly mutates /run/media/... outside Safety gating.


Claim interactivity/UX is implemented here (that belongs to Subsystem 10a Web UX and Subsystem 11a Content Filtering/Editing unless explicitly pulled into 9f by design amendment).



REPOSITORY STATE GATE (SATISFIED)
Repository snapshot (authoritative input)
Path: /home/deck/ai-computer-diagnostician/aletheia-forensis
Command used: tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis
Output: (provided by you; accepted as authoritative for Chat 9f)
Key observed facts from tree (authoritative)


src/aletheia_forensis/dev_diagnosis_test.py exists and runs against /run/media/deck/20 TB/diagnosis_test producing:


POSSIBLE_SAME_RUNTIME and POSSIBLE_EPISODIC_CONTENT findings


persisted DoctorReport JSON under evidence_store/operator_reports/




Safety subsystem exists with schemas:


ApprovalRequestSchema_1.json, ApprovalRecordSchema_1.json, PlanSchema_1.json, DryRunReportSchema_1.json, RejectionRecordSchema_1.json, StopArtifactSchema_1.json




Termination subsystem exists; run_library.py is intentionally not an interactive API and does not return intermediate data.


A prior fix_operator.py existed at repo root but was renamed by you to:


fix_operator.UNSAFE_DISABLED.py (good: removes unsafe direct mutation script)





ACTIVE PROBLEM STATEMENT (Chat 9f objective)
Current behavior


Subsystem 9 currently produces diagnostics (DoctorReport) but does not:


propose a structured correction plan (rename/move/quarantine/delete) under Safety schemas


produce an archive listing output for the scanned library


rank duplicates by quality and propose “best keep” vs discard


provide an interactive human approval loop




What “done” means for Subsystem 9 (implementation target)


A single operator CLI that can:


scan a library root → persist evidence snapshot + objects (already in dev harness form)


run diagnostics + identity/dupe/quality pipeline → persist artifacts


emit Plan + ApprovalRequest describing proposed filesystem edits


support --dry-run producing DryRunReport without touching media


support --apply that requires an ApprovalRecord (explicit human authorization) before any mutation


persist all outputs in evidence_store/ deterministically




Design clarification (important)


The UX interactivity (chat-like interaction, browsing, selection UI) is primarily Subsystem 10a.


Subsystem 9 should still provide a correct, safe, deterministic command-line approval loop (non-UI) because it is the execution backbone.



DESCRIPTIVE (NON-AUTHORITATIVE)
What happened in 9e (why you saw “nothing happened”)


The only working piece you exercised was dev_diagnosis_test.py, which only diagnoses and writes DoctorReport.


The fix_operator.py you showed was a placeholder script that:


had no hashing/identity/quality logic


had no Safety Plan/Approval gating


did not integrate with existing subsystems


therefore it was correctly treated as unsafe and you disabled it.




Why Subsystem 9 isn’t “wasted time”


The evidence snapshot/object persistence, operator report scaffolding, and safety/termination subsystems in-tree are reusable.


What’s missing is the Plan/Approval/Apply pipeline that bridges detection → proposed edits → human approval → execution.


UNKNOWN entries (must be pasted into 9f)


Full Aletheia Forensis Project Charter text (verbatim, locked).


The locked “Subsystem 9” charter/scope text as originally defined (if you have it). If not, Chat 9f must treat scope as UNKNOWN and pin it explicitly.



HAND-OFF COMPLETE — AWAITING APPROVAL

---

## Source user message `a2fa7bf6-4fbd-46b5-bed9-305524e4b771`

well, the fucking charter was the fucking first thing I put in here so you have that.

---

## Source user message `e7d48b6a-326f-4800-8c9c-ad7ef363c473`

you're not supposed to STOP after each step, you're supposed to give me one step at a time and keep going till we're done.

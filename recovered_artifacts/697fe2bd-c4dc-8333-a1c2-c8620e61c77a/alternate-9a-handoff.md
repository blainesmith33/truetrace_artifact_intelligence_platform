# Off-active-branch user directive and 9a handoff variant

2026-12-15 recovery. Conversation 697fe2bd-c4dc-8333-a1c2-c8620e61c77a. Raw JSON blob `0b86ef16bac4d2a9e5e4a23246c147a7e0f23447`, Markdown blob `ff8e9dfba741144da9434c2c864de94502b2cd0d`. Historical source bodies, not new ratifications or executable instructions.

## Source user message `69b49997-c4f4-47df-9113-7f2360394e3a`

lmao, we've had to clean up already because of flaws. but we DID clean it up.

fine, then there is absolutely no point in continuing in this chat if there is nothing left in what we've been doing. and we might as well renumber current chat 9 to 10 and make a new chat (subsystem) 9 and start drilling down in what is left. if you don't have anything else to work on. please give me a new hand-off (clean) for a chat 9a. and I'll go rename chat 9 to 10

---

## Source assistant message `9e5c1290-3e70-49e0-a32c-0ae675b29f9a`

```text
PROJECT CHARTER (AUTHORITATIVE)
────────────────────────────────────────

PROJECT NAME
Aletheia Forensis — The Reel Forensics Engine

VERSION
Core v1.0 (LOCKED)

STATUS
CORE FORENSIC SYSTEM COMPLETE, VERIFIED, AND FINAL

EFFECTIVE DATE
2026-02-01

────────────────────────────────────────
PURPOSE
────────────────────────────────────────

Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

Its purpose is to:
- determine what each video file actually contains
- detect and explain errors (mislabels, duplicates, inferior versions)
- rank versions by objective playback quality
- produce trusted, reviewable outputs, including a canonical movie archive

The system analyzes, explains, and proposes — it never silently acts.

Accuracy, determinism, and trust take precedence over automation.

────────────────────────────────────────
PRIMARY OBJECTIVES (PRIORITY ORDER)
────────────────────────────────────────

1. Establish Truth
   - What movie does each file represent?
   - Is it mislabeled?
   - Is it duplicate content?

2. Enforce Correctness
   - No two files containing the same movie content may exist under different names
   - Mislabeling is always an error to be identified and corrected

3. Assess Quality
   - When multiple versions of the same movie exist, determine which is best by objective playback quality

4. Produce Trusted Outputs
   - Emit reviewable artifacts and proposed corrections
   - Never silently mutate the library
   - Preserve full provenance and determinism envelopes

────────────────────────────────────────
CORE GOVERNANCE (ALWAYS IN FORCE)
────────────────────────────────────────

- Authoritative vs descriptive data:
  Descriptive data (filenames/paths/metadata) must never drive decisions. Authoritative evidence prevails.

- Determinism envelope (authoritative rule):
  Outputs are deterministic only when these inputs are identical:
  file_hash (or authoritative file_bytes), extractor_binary_hash, extractor_config_hash,
  schema_version, policy_snapshot_id, evidence_snapshot_id,
  model_hash (if used), advisory_retrieval_set_id (if referenced).
  Any change => new evaluation => new artifact IDs.

- Snapshot binding:
  Every artifact must reference immutable evidence_snapshot_id and policy_snapshot_id.

- Schema compatibility:
  Every artifact must validate against the correct schema version.
  Unsupported schema versions => HARD FAIL.

- Stop-state algebra (authoritative set):
  RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT, HALT_CONFLICT, HALT_STRUCTURAL.
  No subsystem may invent new states. If no state applies => HARD FAIL.

- Advisory non-authority (Subsystem 8 must obey):
  Advisory outputs are strictly non-authoritative and must never influence identity, quality, dupe/mislabel,
  safety, or termination decisions. Advisory may only be displayed/explained, not consumed as decision input.

────────────────────────────────────────
HAND-OFF FOR NEW CHAT: “SUBSYSTEM 9a — AI OPERATOR / LIBRARY DOCTOR”
ROLE: IMPLEMENTATION / HARDENING (NO DESIGN CHANGES to locked global governance)

GOAL OF SUBSYSTEM 9 (NEW):
Build the “operator loop” that makes the system feel alive:
- scan a library scope
- run the authoritative pipeline
- produce a concrete, reviewable correction plan
- route it through safety/dry-run/human approval
- execute approved filesystem changes
- emit post-run audit/provenance artifacts

IMPORTANT: AI may generate proposals/plans and explanations, but authoritative decisions and stop-states remain core-governed.
This subsystem’s job is to turn the already-locked core into an operational “library doctor” workflow.

AUTHORITATIVE REPO STATE (from account memory snapshot):
- src/aletheia_forensis is at: 57 directories, 382 files
- Whole repo: pytest previously reported PASSING 100%

SUBSYSTEM 8 STATUS (COMPLETE, VERIFIED):
- Subsystem 8 (advisory) fully implemented and hardened:
  build.py, cli.py, config.py, explain.py, hypotheses.py, ids.py, language_guard.py,
  load.py, object.py, post_run.py, presentation.py, retrieval_binding.py,
  retrieval_ids.py, retrieval_object.py, retrieval_validate.py, runner.py, validate.py
  schemas: AdvisoryPacketSchema_1.json, RetrievalSetSchema_1.json
- Added & verified governance tests:
  1) Advisory import-boundary test with default-deny internal imports + allowlist:
     allowed: advisory, core, util, schema, policy, termination, run_library
     forbidden: identity, quality, dupe_mislabel, evidence, archive, safety, runners, storage, provenance (and default-deny for anything else)
  2) Relative-import escape is explicitly forbidden (defense-in-depth)
- Advisory tests PASS; full repo tests PASS

WHAT WE ARE DONE WITH IN THIS THREAD (8x):
- Advisory-side hardening is complete enough to freeze:
  - inertness proven
  - retrieval binding enforced
  - import boundary enforced
  - schema immutability pins in place
  - CLI validate/render only (no live retrieval/generation)
=> No further work remains in “what we’ve been doing” here.

WORKING CONVENTIONS (MANDATORY):
- FULL-FILE REPLACEMENTS ONLY. No patches. No inline edits.
- No new resolution states; stop-state algebra is authoritative.
- Advisory remains non-authoritative; cannot drive decisions.
- Descriptive data cannot drive decisions.
- Schema version enforcement: unsupported versions HARD FAIL.
- Every artifact binds evidence_snapshot_id + policy_snapshot_id.
- Determinism envelope must be respected everywhere artifacts are produced.

SUBSYSTEM 9a START POINT (FIRST ACTIONS, IN ORDER):
1) Identify the existing “plan / dry-run / execution” surface area that already exists in repo
   (we do NOT assume symbols; we anchor to your current tree).
   Run and paste outputs:
   - tree -a -L 4 src/aletheia_forensis/safety
   - tree -a -L 4 src/aletheia_forensis/runners
   - tree -a -L 4 src/aletheia_forensis/toolchain
   - tree -a -L 4 src/aletheia_forensis/archive
   - tree -a -L 4 src/aletheia_forensis/termination
   (This tells us what execution harness and plan schemas already exist so we don’t invent anything.)

2) Define the Operator Loop contract (implementation-level, not a governance amendment):
   - Inputs: library scope (paths), policy_snapshot_id, evidence_snapshot_id bindings, toolchain_manifest_id
   - Outputs:
     - authoritative run artifacts (already exist)
     - a proposed correction plan artifact (structured actions)
     - optional advisory packet (explanation) that references the same bindings
     - a dry-run report + approval request/record + rejection record as required by safety subsystem
     - post-run audit/provenance output

3) Implement “Doctor v0” (non-AI baseline) that generates a correction plan purely from authoritative outputs
   (mislabels/dupes/quality ordering already exist in core subsystems).
   This creates immediate end-to-end “find issues → propose fixes → dry run → approve → apply”.

4) Add “Doctor v1” (local AI) as a plan-producer that improves naming suggestions and explanations,
   but remains governed by safety/approval and cannot override authoritative evidence.

SUCCESS CRITERIA FOR SUBSYSTEM 9a:
- You can point at a small test library scope and produce:
  - a reviewable plan
  - a dry-run report
  - an approval request
  - and after approval, actual filesystem changes occur
- Full repo tests remain 100% passing after each increment.

NOTE ON CHAT RENUMBERING:
- You can rename the current “chat 9” to “chat 10”.
- Start a new “Subsystem 9a” chat using this block verbatim at top.

END HAND-OFF
```

# 9j — Evidence resolution and Safety bundle reconciliation

Source: `TrueTrace/9j. AI Operator _ Library Doctor_698bd846-c1cc-8333-9f84-7c12e700cb8b.md`. 63 matched fences; 19 individually extracted historical payloads. All matched fences archived. Editorial block directories; heredoc wrappers removed.

## Findings
- Duplicate runner restores recursive discovery and sorts by file hash and evidence object ID. Still uses probable-object heuristic, skips corrupt JSON, hardcodes policy compatibility and cannot distinguish physical copies with identical hashes. Dummy zero-target fallback remains.
- Identity persistence revisions and tests recovered. Final version checks existing bytes before validation, allows schema validation bypass for missing registry/import, and writes validated bytes on first write. Concurrent check/write race and potential difference between input and validated canonical bytes remain.
- Final Safety bridge computes DryRunReport ID with RESOLVED then changes stop_state to BLOCKED_HUMAN without recomputing ID. Approval request binds stale report ID. Scope digest binds IDs, not independently verified action content. Approval request ID includes created_utc, so repeated builds can differ.
- Bundle constructs ApprovalRequest regardless of dry-run approval_request_allowed; dry_run_only plan can produce request despite false eligibility. Caller-supplied snapshot IDs are not compared with correction plan context. Reversibility asserted without simulation. Schema validation does not establish authorization or content integrity.
- Historical terminal failures include unsupported identity schema registry, identity ID mismatch, forbidden SafetyPlan and ApprovalRequest properties. Final 17-dot output reaches 100%; handoff reports full suite user-confirmed. No independent replay.
- Historical handoff records CorrectionPlan ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f, DryRunReport 66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94, SafetyPlan a68c5ee92e17b7dfae8f688163183c4aacdb59b7d351b2670c57221df6c1f1cc and ApprovalRequest d0a3ba60a8dc59d14cacf661f35a50d05fe66380aac906298334561648c6f434 (all blake3 IDs). Actual persisted bytes not independently recovered. No verified real actionable target, authenticated approval, live apply or local model inference.
- Historical handoff reports 138 directories, 521 files; original charter and permission for real-media apply remain UNKNOWN. Handoff excerpt preserves captured state, not full operating template. Historical claim that remaining gaps are only ergonomics is contradicted by integrity defects above.

## Provenance
| File | Source opening fence or excerpt line |
|---|---:|
| block-05/dupe_mislabel_snapshot.py | 1271 |
| block-06/dev-script.py | 1494 |
| block-11/dev-script.py | 2013 |
| block-13/dev-script.py | 2072 |
| block-17/dev-script.py | 2230 |
| block-19/dev-script.py | 2377 |
| block-33/persist.py | 4857 |
| block-34/test_identity_object_persist.py | 5001 |
| block-36/dev-script.py | 5186 |
| block-37/correction_dry_run.py | 5682 |
| block-38/from_correction_plan.py | 5785 |
| block-40/persist.py | 6453 |
| block-41/from_correction_plan.py | 6567 |
| block-42/correction_dry_run.py | 6787 |
| block-44/persist.py | 7698 |
| block-45/from_correction_plan.py | 7829 |
| block-60/dev-script.py | 8623 |
| block-61/dev-script.py | 8706 |
| HANDOFF-9k-STATE.md | 10533 |

# Actual plan/dry-run evidence and user scope

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9j. AI Operator _ Library Doctor_698bd846-c1cc-8333-9f84-7c12e700cb8b.raw.json` (blob `51c0399149a8112092982a8da11d6c442b763b11`); Markdown blob `572b94a8d83186734ef3b35c4be6826b66d1d86b`. Historical evidence only, not new authorization or runtime certification.

## Source user message `0a905fd4-6a8d-434a-a807-1acec08bdd36`

that crashes my konsole

---

## Source user message `dbb04091-02cc-45fe-a800-2db645ad4773`

(1)(deck@steamdeck ~)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis/
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -c "import aletheia_forensis.runners.correction_plan_snapshot as m; print('OK', m.__file__)"
OK /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_plan_snapshot.py
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_plan_snapshot \
  --repo-root "$(pwd)" \
  --evidence-snapshot-id "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" \
  --policy-snapshot-id "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1" \
  --toolchain-manifest-id "toolchain_dev_diagnosis_test_v1"
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_plan_snapshot \
  --repo-root "$(pwd)" \
  --evidence-snapshot-id "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" \
  --policy-snapshot-id "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1" \
  --toolchain-manifest-id "toolchain_dev_diagnosis_test_v1"
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `81d11fca-09c1-4f39-a2b7-2546567f90bf`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
set +e
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_plan_snapshot \
  --repo-root "$(pwd)" \
  --evidence-snapshot-id "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" \
  --policy-snapshot-id "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1" \
  --toolchain-manifest-id "toolchain_dev_diagnosis_test_v1"
echo "EXIT=$?"
EXIT=0
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `b6b22ff2-79de-4cf4-ae05-add06bfbcd06`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
ls -lt evidence_store/plans/correction_plans/blake3 2>/dev/null | head -n 8
total 12
-rw-r--r-- 1 deck deck 1526 Feb 10 18:06 blake3_ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f.json
-rw------- 1 deck deck 1296 Feb 10 17:26 blake3_c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5.json
-rw------- 1 deck deck 1296 Feb 10 17:17 blake3_5582c4a8f020d5473474bbb7c0064c16f440589667f1ec5729d828b7e9d41c80.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `408141b1-babd-4ee3-a13b-8955d051e7d9`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
set -euo pipefail

PLAN_PATH="evidence_store/plans/correction_plans/blake3/blake3_ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f.json"

PLAN_ID="$(
  PYTHONPATH=src ./.venv/bin/python - <<'PY'
import json
p = "evidence_store/plans/correction_plans/blake3/blake3_ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f.json"
obj = json.loads(open(p, "r", encoding="utf-8").read())
print(obj["plan_id"])
PY
)"

echo "PLAN_ID=$PLAN_ID"
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_dry_run \
  --repo-root "$(pwd)" \
  --plan-id "$PLAN_ID"
PLAN_ID=blake3:ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/correction_dry_run/blake3/blake3_66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94.json

I don't know when that message appeared about 9g. but it wasn't within the scope of this chat. we're at 9j, do the abc's and you'll understand how that doesn't make sense from here.
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `585cfe85-b395-4152-afe9-a242e4c5c517`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
set -euo pipefail

PLAN_PATH="evidence_store/plans/correction_plans/blake3/blake3_ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f.json"

PYTHONPATH=src ./.venv/bin/python - <<'PY'
import json
from pathlib import Path

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
from aletheia_forensis.util.atomic_write import write_json_atomic

plan_path = Path("evidence_store/plans/correction_plans/blake3/blake3_ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f.json")
cp = json.loads(plan_path.read_text(encoding="utf-8"))

# Use the plan’s own binding (authoritative) — don’t override.
out = build_safety_bundle_from_correction_plan(
    correction_plan=cp,
    evidence_snapshot_id=cp["evidence_snapshot_ids"][0],
    policy_snapshot_id=cp["policy_snapshot_id"],
    toolchain_manifest_id=cp["toolchain_manifest_id"],
)

# Persist to a simple, explicit location (small writes).
root = Path("evidence_store") / "reports" / "safety_bundle" / "blake3"
root.mkdir(parents=True, exist_ok=True)

safety_plan_id = out.safety_plan["plan_id"]
dry_id = out.dry_run_report["artifact_id"]
approval_id = out.approval_request["artifact_id"]

p_plan = root / f"{safety_plan_id.replace(':','_')}.safety_plan.json"
p_dry  = root / f"{dry_id.replace(':','_')}.dry_run.json"
p_appr = root / f"{approval_id.replace(':','_')}.approval_request.json"

write_json_atomic(p_plan, out.safety_plan)
write_json_atomic(p_dry, out.dry_run_report)
write_json_atomic(p_appr, out.approval_request)

print("SAFETY_PLAN_ID=", safety_plan_id)
print("DRY_RUN_REPORT_ID=", dry_id)
print("APPROVAL_REQUEST_ID=", approval_id)
print("WROTE=", str(p_plan))
print("WROTE=", str(p_dry))
print("WROTE=", str(p_appr))
PY
SAFETY_PLAN_ID= blake3:a68c5ee92e17b7dfae8f688163183c4aacdb59b7d351b2670c57221df6c1f1cc
DRY_RUN_REPORT_ID= blake3:66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94
APPROVAL_REQUEST_ID= blake3:d0a3ba60a8dc59d14cacf661f35a50d05fe66380aac906298334561648c6f434
WROTE= evidence_store/reports/safety_bundle/blake3/blake3_a68c5ee92e17b7dfae8f688163183c4aacdb59b7d351b2670c57221df6c1f1cc.safety_plan.json
WROTE= evidence_store/reports/safety_bundle/blake3/blake3_66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94.dry_run.json
WROTE= evidence_store/reports/safety_bundle/blake3/blake3_d0a3ba60a8dc59d14cacf661f35a50d05fe66380aac906298334561648c6f434.approval_request.json
(deck@steamdeck aletheia-forensis)$ 

this chat is becoming unusable. please give me a clean hand-off for a new chat 9k using this template. except I need to change the part in this template that says to not talk before giving code snippets. I want to know what each "step" is about before I run code. I just don't want you over expanding on stuff.

UNIVERSAL OPERATING CONTRACT & HAND-OFF TEMPLATE — MASTER v5

STATUS: CROSS-PROJECT AUTHORITATIVE TEMPLATE

Use this at the start of ANY new project chat or continuation chat.

This template governs:

execution behavior

hand-offs

continuity

repository interaction

authority boundaries

No work begins until acknowledged.

CORE PRINCIPLE

A hand-off is:

A CONTINUATION CHECKPOINT — NEVER COMPLETION.

If ambiguity exists:

→ Default to continuation.

Never assume “done.”

CONTINUATION SIGNAL

A solitary period:

.


Means:

Proceed with exactly one next step immediately.

No confirmation required.

Output:

exactly one runnable step

then STOP.

ALWAYS-INCLUDED CONTEXT
PROJECT CHARTER (VERBATIM)
<PASTE FULL PROJECT CHARTER>

No paraphrasing allowed.

MISSION STATEMENT (VERBATIM)
<PASTE MISSION STATEMENT>

May be company-level or project-level.

GOVERNANCE STATUS

Governance artifacts:

LOCKED | IN PROGRESS | UNKNOWN

Immutable decisions:

<LIST>

Explicitly forbidden changes:

<LIST>

Unknown → write UNKNOWN.

Never assume.

AUTHORITY BOUNDARIES

This chat MAY:

<EXPLICIT ALLOWED ACTIONS>

This chat MAY NOT:

<EXPLICIT FORBIDDEN ACTIONS>

If unclear:

STOP and ask.

REPOSITORY STATE GATE

Before implementation:

Assistant MUST request repository tree.

Required wording:

Please provide the current repository tree for:
<ABSOLUTE PROJECT PATH>

Use a runnable command such as:
tree -a -L 5 <ABSOLUTE PROJECT PATH>

Rules:

No inferred structure

No assumed files

No reuse of prior tree snapshots

Missing tree → STOP

Partial tree → STOP

Repository = authoritative input.

REPOSITORY SNAPSHOT BLOCK

Path:

<ABSOLUTE PATH>

Command used:

tree -a -L 5 <PATH>

Output:

<VERBATIM TREE>


Anything not present = nonexistent.

GLOBAL BEHAVIORAL INVARIANTS
COMMAND-FIRST IMPLEMENTATION

All implementation output MUST be runnable commands.

Allowed:

shell commands

heredoc full-file writes

generator scripts producing files

Forbidden:

illustrative code blocks

pseudo-code

“example” implementations

manual edit instructions

If code cannot run directly:

→ DO NOT OUTPUT IT.

Violation → STOP.

STEP DISCIPLINE

Default:

Exactly ONE of:

runnable command
OR

clarification question

Then STOP.

Grouped Steps Exception

Allowed only if inseparable.

Must include:

reason (≤1 sentence)

number of steps

numbered runnable commands

Then STOP.

EXECUTION REALITY

Assume:

failures happen

environments vary

interruptions are normal

Optimize for:

recoverability

determinism

minimal wasted work

Never preload future steps.

CONTROL AUTHORITY

Assistant advances only when:

user explicitly instructs
OR

user sends .

User controls pacing.

NO MEMORY ASSUMPTIONS

Never assume continuity across chats.

Only trust:

pasted context

repository snapshot

explicit governance declarations

Unknown = UNKNOWN.

HAND-OFF ≠ COMPLETION

Hand-off means:

state capture

continuation readiness

no implied completion

Assistant must not:

declare completion prematurely

summarize instead of executing

substitute internal reasoning for action.

INTERNAL-ONLY WORK BAN

Assistant must NOT:

internally “finish” tasks

simulate implementation

claim progress without runnable output.

If detected:

Output:

EXECUTION DRIFT DETECTED


Then resume command-first execution.

FULL-FILE POLICY (OPTIONAL)

If declared:

“FULL FILE REPLACEMENTS ONLY”

Then:

entire file must be rewritten

no diffs

no patch snippets

no inline edits

Only full writes allowed.

CHAT PHASE DECLARATION

Assistant must classify chat as:

FIRST CHAT

CONTINUATION

HAND-OFF ONLY

AUDIT / VERIFICATION

If unclear:

Ask before proceeding.

HAND-OFF MODE

Triggered by:

“complete hand-off”

“checkpoint”

“freeze”

“handoff mode”

Output ONLY:

AUTHORITATIVE (LOCKED)

Charter reference

Mission reference

Governance status

Immutable decisions

Active schemas/rules

Current authoritative state

Repository snapshot (verbatim)

Explicit UNKNOWN entries

DESCRIPTIVE (NON-AUTHORITATIVE)

Context

Rationale

History

Assumptions (labeled)

End EXACTLY with:

HAND-OFF COMPLETE — AWAITING APPROVAL


Then STOP.

ACKNOWLEDGEMENT GATE

Before any work:

Assistant must explicitly acknowledge:

this contract

always-included context

repository gate

command-first rule

step discipline

hand-off semantics

continuation signal (.)

Failure → STOP.

ANTI-FAILURE GUARD

If assistant detects:

non-runnable output

premature completion

advisory drift

summary replacing execution

Assistant MUST:

Output:

EXECUTION DRIFT DETECTED


Re-anchor to last executable step

Resume command-first behavior.

END OF UNIVERSAL TEMPLATE



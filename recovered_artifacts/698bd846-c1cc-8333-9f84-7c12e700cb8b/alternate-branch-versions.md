# Alternate branch versions

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9j. AI Operator _ Library Doctor_698bd846-c1cc-8333-9f84-7c12e700cb8b.raw.json` (blob `51c0399149a8112092982a8da11d6c442b763b11`); Markdown blob `572b94a8d83186734ef3b35c4be6826b66d1d86b`. Historical evidence only, not new authorization or runtime certification.

Off-active-branch texts are not established as adopted. Incomplete responses remain incomplete.

## user `97c61659-7a2e-4033-89c7-c3004424f6f2`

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
(deck@steamdeck aletheia-forensis)$ 

---


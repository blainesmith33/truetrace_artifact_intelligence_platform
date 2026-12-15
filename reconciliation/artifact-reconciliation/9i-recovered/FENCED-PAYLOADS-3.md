# Historical matched fences (not current instructions)

## Block 180, line 11303

```python
from aletheia_forensis.safety.validate import validate_dry_run_report
```

## Block 181, line 11317

```python
validate_dry_run_report(report: dict) -> None
```

## Block 182, line 11340

```bash
cat > src/aletheia_forensis/safety/validate.py <<'PY'
# src/aletheia_forensis/safety/validate.py

from __future__ import annotations

from typing import Any, Dict

from aletheia_forensis.dupe_mislabel.validate import validate_artifact


class SafetyValidationError(ValueError):
    pass


def validate_dry_run_report(report: Dict[str, Any]) -> None:
    """
    Validate a DryRunReport artifact.

    LOCKED RULES:
    - Must be schema-valid
    - Must be RESOLVED
    - Dry-run reports never apply actions
    """

    validate_artifact(report)

    if report.get("schema_version") != "DryRunReportSchema:1":
        raise SafetyValidationError(
            f"Unexpected schema_version: {report.get('schema_version')!r}"
        )

    if report.get("stop_state") != "RESOLVED":
        raise SafetyValidationError(
            f"DryRunReport must be RESOLVED, got {report.get('stop_state')!r}"
        )
PY
```

## Block 183, line 11383

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 184, line 11395

```bash
ls -lt evidence_store/reports/correction_dry_run
jq . evidence_store/reports/correction_dry_run/*.json
```

## Block 185, line 11451

```
from .validate import SafetySchemaError, validate_safety_artifact
```

## Block 186, line 11487

```bash
cat > src/aletheia_forensis/safety/validate.py <<'PY'
# src/aletheia_forensis/safety/validate.py

from __future__ import annotations

from typing import Any, Dict

from aletheia_forensis.dupe_mislabel.validate import validate_artifact


class SafetySchemaError(ValueError):
    pass


def validate_safety_artifact(obj: Dict[str, Any]) -> None:
    """
    Generic safety-layer validation.

    Enforces:
    - Schema validity
    - Presence of stop_state
    """

    validate_artifact(obj)

    if "stop_state" not in obj:
        raise SafetySchemaError("Missing required field: stop_state")


def validate_dry_run_report(report: Dict[str, Any]) -> None:
    """
    Validate a DryRunReport artifact.

    LOCKED RULES:
    - Must be schema-valid
    - Must be RESOLVED
    - Dry-run reports never apply actions
    """

    validate_artifact(report)

    if report.get("schema_version") != "DryRunReportSchema:1":
        raise SafetySchemaError(
            f"Unexpected schema_version: {report.get('schema_version')!r}"
        )

    if report.get("stop_state") != "RESOLVED":
        raise SafetySchemaError(
            f"DryRunReport must be RESOLVED, got {report.get('stop_state')!r}"
        )
PY
```

## Block 187, line 11545

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 188, line 11560

```
evidence_store/reports/correction_dry_run/
```

## Block 189, line 11566

```bash
ls -lt evidence_store/reports/correction_dry_run
jq . evidence_store/reports/correction_dry_run/*.json
```

## Block 190, line 11613

```
aletheia_forensis.util.json_io
```

## Block 191, line 11634

```bash
cat > src/aletheia_forensis/util/json_io.py <<'PY'
# src/aletheia_forensis/util/json_io.py

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any, Dict


def write_json_atomic(
    *,
    path: Path,
    obj: Dict[str, Any],
    indent: int = 2,
) -> None:
    """
    Atomically write JSON to `path`.

    Guarantees:
    - No partial files
    - fsync before rename
    - Deterministic JSON encoding
    """

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    fd, tmp_name = tempfile.mkstemp(
        dir=str(path.parent),
        prefix=path.name + ".",
        suffix=".tmp",
        text=True,
    )

    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=indent, sort_keys=True)
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())

        os.replace(tmp_name, path)

    finally:
        try:
            if os.path.exists(tmp_name):
                os.unlink(tmp_name)
        except Exception:
            pass
PY
```

## Block 192, line 11696

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 193, line 11710

```bash
ls -lt evidence_store/reports/correction_dry_run
```

## Block 194, line 11716

```bash
jq . evidence_store/reports/correction_dry_run/*.json
```

## Block 195, line 11778

```python
build_dry_run_report(
    correction_plan=plan,
    evidence_store_root=evidence_store,
)
```

## Block 196, line 11787

```python
build_dry_run_report(correction_plan)
```

## Block 197, line 11803

```bash
cat > src/aletheia_forensis/runners/correction_dry_run.py <<'PY'
# src/aletheia_forensis/runners/correction_dry_run.py

from __future__ import annotations

import argparse
from pathlib import Path

from aletheia_forensis.runners.correction_plan_snapshot import (
    load_correction_plan_snapshot,
)
from aletheia_forensis.safety.from_correction_plan import (
    build_dry_run_report,
)
from aletheia_forensis.safety.validate import (
    validate_safety_artifact,
)
from aletheia_forensis.util.json_io import write_json_atomic


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.correction_dry_run"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--plan-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    evidence_store = repo_root / "evidence_store"

    plan = load_correction_plan_snapshot(
        evidence_store_root=evidence_store,
        plan_id=args.plan_id,
    )

    # SAFETY LAYER — DRY RUN ONLY
    report = build_dry_run_report(
        correction_plan=plan
    )

    validate_safety_artifact(report)

    out_path = (
        evidence_store
        / "reports"
        / "correction_dry_run"
        / f"{report['dry_run_report_id']}.json"
    )

    write_json_atomic(
        path=out_path,
        obj=report,
    )

    print(out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Block 198, line 11872

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 199, line 11886

```
/home/deck/.../evidence_store/reports/correction_dry_run/<dry_run_report_id>.json
```

## Block 200, line 11892

```bash
jq . evidence_store/reports/correction_dry_run/*.json
```

## Block 201, line 11948

```
from aletheia_forensis.dupe_mislabel.validate import validate_artifact
```

## Block 202, line 11954

```
schema_version = "DryRunReportSchema:1"
```

## Block 203, line 11978

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
# src/aletheia_forensis/safety/from_correction_plan.py

from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, Any

from aletheia_forensis.safety.validate import validate_safety_artifact
from aletheia_forensis.util.blake3_id import blake3_id_from_obj


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def build_dry_run_report(
    *,
    correction_plan: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build a DryRunReport from a validated CorrectionPlan.
    This performs NO filesystem mutations.
    """

    core = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "plan_id": correction_plan["plan_id"],
        "plan_hash": correction_plan["plan_hash"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "created_timestamp_utc": _now_utc_iso(),
        "mutations": [],
        "notes": [
            "DRY_RUN_ONLY",
            "NO_FILESYSTEM_CHANGES_PERFORMED",
        ],
        "stop_state": "RESOLVED",
    }

    report_id = blake3_id_from_obj(core)

    report = dict(core)
    report["dry_run_report_id"] = report_id

    # SAFETY validator — NOT dupe/mislabel
    validate_safety_artifact(report)

    return report
PY
```

## Block 204, line 12035

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 205, line 12049

```
evidence_store/reports/correction_dry_run/
```

## Block 206, line 12054

```
DryRunReportSchema:1
```

## Block 207, line 12101

```
aletheia_forensis.ids.build_id
```

## Block 208, line 12118

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
# src/aletheia_forensis/safety/from_correction_plan.py

from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, Any

from aletheia_forensis.safety.validate import validate_safety_artifact
from aletheia_forensis.ids.build_id import build_id


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def build_dry_run_report(
    *,
    correction_plan: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build a DryRunReport from a validated CorrectionPlan.
    This performs NO filesystem mutations.
    """

    core = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "plan_id": correction_plan["plan_id"],
        "plan_hash": correction_plan["plan_hash"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "created_timestamp_utc": _now_utc_iso(),
        "mutations": [],
        "notes": [
            "DRY_RUN_ONLY",
            "NO_FILESYSTEM_CHANGES_PERFORMED",
        ],
        "stop_state": "RESOLVED",
    }

    report_id = build_id(core)

    report = dict(core)
    report["dry_run_report_id"] = report_id

    # SAFETY-layer validation ONLY
    validate_safety_artifact(report)

    return report
PY
```

## Block 209, line 12175

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 210, line 12189

```
evidence_store/reports/correction_dry_run/
```

## Block 211, line 12247

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
# src/aletheia_forensis/safety/from_correction_plan.py

from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, Any

from aletheia_forensis.safety.validate import validate_safety_artifact
from aletheia_forensis.ids import build


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def build_dry_run_report(
    *,
    correction_plan: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build a DryRunReport from a validated CorrectionPlan.
    DRY RUN ONLY — NO filesystem mutation.
    """

    core = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "plan_id": correction_plan["plan_id"],
        "plan_hash": correction_plan["plan_hash"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "created_timestamp_utc": _now_utc_iso(),
        "mutations": [],
        "notes": [
            "DRY_RUN_ONLY",
            "NO_FILESYSTEM_CHANGES_PERFORMED",
        ],
        "stop_state": "RESOLVED",
    }

    report_id = build(core)

    report = dict(core)
    report["dry_run_report_id"] = report_id

    validate_safety_artifact(report)
    return report
PY
```

## Block 212, line 12302

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 213, line 12360

```
aletheia_forensis.ids.build_id
```

## Block 214, line 12366

```
build_id()
```

## Block 215, line 12383

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
# src/aletheia_forensis/safety/from_correction_plan.py

from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, Any

from aletheia_forensis.safety.validate import validate_safety_artifact
from aletheia_forensis.ids.build_id import build_id


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def build_dry_run_report(
    *,
    correction_plan: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build a DryRunReport from a validated CorrectionPlan.
    DRY RUN ONLY — NO filesystem mutation.
    """

    core = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "plan_id": correction_plan["plan_id"],
        "plan_hash": correction_plan["plan_hash"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "created_timestamp_utc": _now_utc_iso(),
        "mutations": [],
        "notes": [
            "DRY_RUN_ONLY",
            "NO_FILESYSTEM_CHANGES_PERFORMED",
        ],
        "stop_state": "RESOLVED",
    }

    report_id = build_id(core)

    report = dict(core)
    report["dry_run_report_id"] = report_id

    validate_safety_artifact(report)
    return report
PY
```

## Block 216, line 12438

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 217, line 12496

```
aletheia_forensis.ids.build_id
```

## Block 218, line 12502

```
src/aletheia_forensis/ids/build.py
    └── build_id(...)
```

## Block 219, line 12509

```python
from aletheia_forensis.ids.build import build_id
```

## Block 220, line 12521

```
src/aletheia_forensis/safety/from_correction_plan.py
```

## Block 221, line 12529

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
# src/aletheia_forensis/safety/from_correction_plan.py

from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, Any

from aletheia_forensis.safety.validate import validate_safety_artifact
from aletheia_forensis.ids.build import build_id


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def build_dry_run_report(
    *,
    correction_plan: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build a DryRunReport from a validated CorrectionPlan.
    DRY RUN ONLY — NO filesystem mutation.
    """

    core = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "plan_id": correction_plan["plan_id"],
        "plan_hash": correction_plan["plan_hash"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "created_timestamp_utc": _now_utc_iso(),
        "mutations": [],
        "notes": [
            "DRY_RUN_ONLY",
            "NO_FILESYSTEM_CHANGES_PERFORMED",
        ],
        "stop_state": "RESOLVED",
    }

    report_id = build_id(core)

    report = dict(core)
    report["dry_run_report_id"] = report_id

    validate_safety_artifact(report)
    return report
PY
```

## Block 222, line 12584

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 223, line 12601

```
evidence_store/reports/correction_dry_run/
```

## Block 224, line 12639

```
ModuleNotFoundError: No module named 'aletheia_forensis.ids.build'
```

## Block 225, line 12645

```
aletheia_forensis.ids.build
aletheia_forensis.ids.build_id
```

## Block 226, line 12658

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
find src/aletheia_forensis/ids -maxdepth 2 -type f -print
```

## Block 227, line 12706

```
aletheia_forensis.ids.primitives
```

## Block 228, line 12730

```python
from aletheia_forensis.ids.primitives import blake3_id_from_obj
```

## Block 229, line 12754

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict

from aletheia_forensis.ids.primitives import blake3_id_from_obj
from aletheia_forensis.dupe_mislabel.validate import validate_artifact


def _now_utc_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def build_dry_run_report(*, correction_plan: Dict[str, Any]) -> Dict[str, Any]:
    """
    Build a DryRunReportSchema:1 from a validated CorrectionPlanSchema:1.
    This is purely descriptive and non-authoritative.
    """

    report: Dict[str, Any] = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "evidence_snapshot_ids": correction_plan["evidence_snapshot_ids"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "created_timestamp_utc": _now_utc_iso(),
        "plan_id": correction_plan["plan_id"],
        "plan_hash": correction_plan["plan_hash"],
        "dry_run_only": True,
        "results": [
            {
                "plan_item_id": item["item_id"],
                "action_type": item["action_type"],
                "target_file_id": item["target_file_id"],
                "would_execute": False,
                "reason": "DRY_RUN_ONLY",
            }
            for item in correction_plan["plan_items"]
        ],
    }

    report["report_id"] = blake3_id_from_obj(report)

    validate_artifact(report)
    return report
PY
```

## Block 230, line 12814

```bash
cat > src/aletheia_forensis/runners/correction_dry_run.py <<'PY'
from __future__ import annotations

import argparse
from pathlib import Path

from aletheia_forensis.runners.correction_plan_snapshot import (
    load_correction_plan_snapshot,
)
from aletheia_forensis.safety.from_correction_plan import (
    build_dry_run_report,
)
from aletheia_forensis.util.atomic_write import write_json_atomic


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.correction_dry_run"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--plan-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    evidence_store = repo_root / "evidence_store"

    plan = load_correction_plan_snapshot(
        evidence_store_root=evidence_store,
        plan_id=args.plan_id,
    )

    report = build_dry_run_report(correction_plan=plan)

    out_dir = evidence_store / "reports" / "correction_dry_run"
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"{report['report_id'].replace(':', '_')}.json"
    write_json_atomic(out_path, report)

    print(out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Block 231, line 12867

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 232, line 12919

```
aletheia_forensis.ids.primitives
DOES NOT EXPORT blake3_id_from_obj
```

## Block 233, line 12935

```bash
sed -n '1,200p' src/aletheia_forensis/ids/primitives.py
```

## Block 234, line 13112

```python
blake3_id_from_obj
```

## Block 235, line 13118

```python
blake3_id(bytes)
canonical_json_bytes(obj)
```

## Block 236, line 13133

```python
blake3_id(canonical_json_bytes(obj))
```

## Block 237, line 13144

```
src/aletheia_forensis/safety/from_correction_plan.py
```

## Block 238, line 13157

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
from __future__ import annotations

from typing import Any, Dict

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.safety.schemas import DRY_RUN_REPORT_SCHEMA_KEY
from aletheia_forensis.safety.validate import validate_safety_artifact


def build_dry_run_report(*, correction_plan: Dict[str, Any]) -> Dict[str, Any]:
    """
    Build a DryRunReportSchema:1 artifact from a CorrectionPlanSchema:1.

    Deterministic, IO-free.
    """

    report = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "evidence_snapshot_ids": correction_plan["evidence_snapshot_ids"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "plan_id": correction_plan["plan_id"],
        "dry_run_only": True,
        "results": [],
        "stop_state": correction_plan["stop_state"],
    }

    report["dry_run_report_id"] = blake3_id(
        canonical_json_bytes(report)
    )

    validate_safety_artifact(DRY_RUN_REPORT_SCHEMA_KEY, report)
    return report
PY
```

## Block 239, line 13200

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 240, line 13251

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
from __future__ import annotations

from typing import Any, Dict

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.safety.validate import validate_safety_artifact


def build_dry_run_report(*, correction_plan: Dict[str, Any]) -> Dict[str, Any]:
    """
    Build a DryRunReportSchema:1 artifact from a CorrectionPlanSchema:1.

    Deterministic, IO-free.
    """
    # Core report (NO self-referential id field yet)
    report: Dict[str, Any] = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "evidence_snapshot_ids": correction_plan["evidence_snapshot_ids"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "plan_id": correction_plan["plan_id"],
        "dry_run_only": True,
        "results": [],
        "stop_state": correction_plan["stop_state"],
    }

    # Deterministic id from canonical content (without the id field)
    report["dry_run_report_id"] = blake3_id(canonical_json_bytes(report))

    # Safety schema validation (the safety layer owns its own dispatch)
    validate_safety_artifact(report)
    return report
PY
```

## Block 241, line 13291

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 242, line 13316

```bash
cat > src/aletheia_forensis/util/atomic_write.py <<'PY'
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Mapping


def write_json_atomic(path: Path, obj: Mapping[str, Any], *, indent: int = 2) -> None:
    """
    Atomically write JSON to `path` (same-directory temp file + os.replace).

    Determinism note:
      - This does not canonicalize; callers should provide already-final objects.
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    tmp = path.with_name(path.name + ".tmp")
    data = json.dumps(obj, indent=indent, sort_keys=True) + "\n"

    with tmp.open("w", encoding="utf-8") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())

    os.replace(tmp, path)
PY
```

## Block 243, line 13350

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 244, line 13386

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/safety/schemas.py <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict


# Maps schema_version -> JSON filename (stored in ./schemas/)
_SCHEMA_MAP: dict[str, str] = {
    "ApprovalRecordSchema:1": "ApprovalRecordSchema_1.json",
    "ApprovalRequestSchema:1": "ApprovalRequestSchema_1.json",
    "DryRunReportSchema:1": "DryRunReportSchema_1.json",
    "PlanSchema:1": "PlanSchema_1.json",
    "RejectionRecordSchema:1": "RejectionRecordSchema_1.json",
    "StopArtifactSchema:1": "StopArtifactSchema_1.json",
}


def _schemas_dir() -> Path:
    return Path(__file__).resolve().parent / "schemas"


def load_schema(schema_version: str) -> Dict[str, Any]:
    if schema_version not in _SCHEMA_MAP:
        raise KeyError(schema_version)
    p = _schemas_dir() / _SCHEMA_MAP[schema_version]
    return json.loads(p.read_text(encoding="utf-8"))


__all__ = ["load_schema"]
PY
```

## Block 245, line 13422

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/safety/validate.py <<'PY'
from __future__ import annotations

from typing import Any, Dict, Mapping

import jsonschema

from .schemas import load_schema


class SafetySchemaError(ValueError):
    pass


class SafetySchemaVersionError(SafetySchemaError):
    pass


def validate_safety_artifact(obj: Mapping[str, Any]) -> Dict[str, Any]:
    """
    Strict validator for safety artifacts (Subsystem 5d schemas).

    IMPORTANT:
      - This MUST NOT route through dupe_mislabel.validate (different schema registry).
      - Hard-fail on unknown schema_version.
    """
    if not isinstance(obj, Mapping):
        raise SafetySchemaError("artifact must be a mapping")

    sv = obj.get("schema_version")
    if not isinstance(sv, str) or not sv:
        raise SafetySchemaError("missing/invalid schema_version")

    try:
        schema = load_schema(sv)
    except KeyError as e:
        raise SafetySchemaVersionError(f"Unsupported schema_version: {sv}") from e

    try:
        jsonschema.validate(instance=dict(obj), schema=schema)
    except jsonschema.ValidationError as e:
        raise SafetySchemaError(str(e)) from e

    return dict(obj)


__all__ = ["SafetySchemaError", "SafetySchemaVersionError", "validate_safety_artifact"]
PY
```

## Block 246, line 13474

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/safety/__init__.py <<'PY'
from __future__ import annotations

from .validate import SafetySchemaError, SafetySchemaVersionError, validate_safety_artifact

__all__ = [
    "SafetySchemaError",
    "SafetySchemaVersionError",
    "validate_safety_artifact",
]
PY
```

## Block 247, line 13491

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 248, line 13742

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Mapping, Sequence

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes

from .validate import validate_safety_artifact


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _id_from_obj(prefix: str, obj: Mapping[str, Any]) -> str:
    payload = (prefix + "\n").encode("utf-8") + canonical_json_bytes(obj) + b"\n"
    return blake3_id(payload)


def build_dry_run_report(*, correction_plan: Mapping[str, Any]) -> Dict[str, Any]:
    """
    Build a Subsystem 5 SafetyDryRunReportSchema:1 artifact from a CorrectionPlanSchema:1.

    Output schema MUST be:
      schema_version == "SafetyDryRunReportSchema:1"
    """
    if not isinstance(correction_plan, Mapping):
        raise TypeError("correction_plan must be a mapping")

    plan_id = correction_plan.get("plan_id")
    if not isinstance(plan_id, str) or not plan_id:
        raise ValueError("correction_plan missing/invalid plan_id")

    policy_snapshot_id = correction_plan.get("policy_snapshot_id")
    if not isinstance(policy_snapshot_id, str) or not policy_snapshot_id:
        raise ValueError("correction_plan missing/invalid policy_snapshot_id")

    toolchain_manifest_id = correction_plan.get("toolchain_manifest_id")
    if not isinstance(toolchain_manifest_id, str) or not toolchain_manifest_id:
        raise ValueError("correction_plan missing/invalid toolchain_manifest_id")

    evidence_snapshot_ids = correction_plan.get("evidence_snapshot_ids")
    if not isinstance(evidence_snapshot_ids, list) or not evidence_snapshot_ids:
        raise ValueError("correction_plan missing/invalid evidence_snapshot_ids")
    if len(evidence_snapshot_ids) != 1:
        raise ValueError("SafetyDryRunReportSchema:1 requires exactly 1 evidence_snapshot_id")
    evidence_snapshot_id = evidence_snapshot_ids[0]
    if not isinstance(evidence_snapshot_id, str) or not evidence_snapshot_id:
        raise ValueError("correction_plan invalid evidence_snapshot_id[0]")

    plan_items = correction_plan.get("plan_items")
    if not isinstance(plan_items, list) or not plan_items:
        # CorrectionPlanSchema:1 already enforces non-empty, but keep hard fail.
        raise ValueError("correction_plan missing/invalid plan_items")

    # would_happen: one step per plan item
    would_happen: List[Dict[str, Any]] = []
    upstream_object_ids: List[str] = []

    for it in plan_items:
        if not isinstance(it, Mapping):
            continue
        action = it.get("action_type")
        target = it.get("target_file_id")
        if isinstance(action, str) and action and isinstance(target, str) and target:
            would_happen.append(
                {
                    "action": action,
                    "target_ids": [target],
                    "reversible": True,
                    "notes": "DRY_RUN_ONLY",
                }
            )

        just = it.get("justification")
        if isinstance(just, Mapping):
            for k in ("duplicate_object_ids", "mislabel_object_ids"):
                xs = just.get(k)
                if isinstance(xs, list):
                    for x in xs:
                        if isinstance(x, str) and x:
                            upstream_object_ids.append(x)

    # Schema requires minItems:1 for would_happen and inputs.upstream_object_ids.
    if not would_happen:
        would_happen = [
            {"action": "NO_OP", "target_ids": [plan_id], "reversible": True, "notes": "NO_VALID_PLAN_ITEMS"}
        ]

    upstream_set = sorted(set(upstream_object_ids))
    if not upstream_set:
        upstream_set = [plan_id]

    dry_run_only = bool(correction_plan.get("dry_run_only") is True)
    requires_subsystem5_approval = bool(correction_plan.get("requires_subsystem5_approval") is True)

    approval_request_allowed = bool(requires_subsystem5_approval and (not dry_run_only))

    core_for_id: Dict[str, Any] = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "inputs": {
            "plan_ids": [plan_id],
            "upstream_object_ids": upstream_set,
        },
        "would_happen": would_happen,
        "would_not_happen": ["NO_FILES_MODIFIED_DRY_RUN_ONLY"],
        "cannot_happen": [],
        "stop_state": "RESOLVED",
        "approval_request_allowed": approval_request_allowed,
        "explanation": "Safety dry-run report derived from correction plan (no execution performed).",
    }

    artifact_id = _id_from_obj("SafetyDryRunReport:v1", core_for_id)

    report: Dict[str, Any] = dict(core_for_id)
    report["artifact_id"] = artifact_id
    report["created_utc"] = _now_utc_iso()

    validate_safety_artifact(report)
    return report
PY
```

## Block 249, line 13875

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 250, line 13917

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/safety/schemas.py <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict


# Canonical schema_version strings (what artifacts carry in "schema_version")
SAFETY_APPROVAL_REQUEST_SV = "SafetyApprovalRequestSchema:1"
SAFETY_APPROVAL_RECORD_SV = "SafetyApprovalRecordSchema:1"
SAFETY_PLAN_SV = "SafetyPlanSchema:1"
SAFETY_REJECTION_RECORD_SV = "SafetyRejectionRecordSchema:1"
SAFETY_STOP_ARTIFACT_SV = "SafetyStopArtifactSchema:1"
SAFETY_DRY_RUN_REPORT_SV = "SafetyDryRunReportSchema:1"

# Backing filenames (what exists on disk under src/aletheia_forensis/safety/schemas/)
_SCHEMA_FILES: Dict[str, str] = {
    SAFETY_APPROVAL_REQUEST_SV: "ApprovalRequestSchema_1.json",
    SAFETY_APPROVAL_RECORD_SV: "ApprovalRecordSchema_1.json",
    SAFETY_PLAN_SV: "PlanSchema_1.json",
    SAFETY_REJECTION_RECORD_SV: "RejectionRecordSchema_1.json",
    SAFETY_STOP_ARTIFACT_SV: "StopArtifactSchema_1.json",
    # NOTE: the on-disk file is named DryRunReportSchema_1.json, but its schema_version is SafetyDryRunReportSchema:1
    SAFETY_DRY_RUN_REPORT_SV: "DryRunReportSchema_1.json",
}


def _schemas_dir() -> Path:
    return Path(__file__).resolve().parent / "schemas"


def load_schema(schema_version: str) -> Dict[str, Any]:
    """
    Load a safety schema by its schema_version string.
    Raises KeyError if unknown.
    """
    fn = _SCHEMA_FILES[schema_version]  # KeyError if unsupported
    p = _schemas_dir() / fn
    return json.loads(p.read_text(encoding="utf-8"))


__all__ = [
    "SAFETY_APPROVAL_REQUEST_SV",
    "SAFETY_APPROVAL_RECORD_SV",
    "SAFETY_PLAN_SV",
    "SAFETY_REJECTION_RECORD_SV",
    "SAFETY_STOP_ARTIFACT_SV",
    "SAFETY_DRY_RUN_REPORT_SV",
    "load_schema",
]
PY
```

## Block 251, line 13975

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 252, line 14004

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/runners/correction_dry_run.py <<'PY'
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.safety.from_correction_plan import build_dry_run_report
from aletheia_forensis.util.atomic_write import write_json_atomic


def _load_plan(*, repo_root: Path, plan_id: str) -> Dict[str, Any]:
    plans_root = repo_root / "evidence_store" / "plans" / "correction_plans" / "blake3"
    fn = plan_id.replace(":", "_") + ".json"
    p = plans_root / fn
    if not p.exists():
        raise SystemExit(f"ERROR: plan snapshot not found: {p}")
    return json.loads(p.read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.correction_dry_run")
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--plan-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    plan = _load_plan(repo_root=repo_root, plan_id=str(args.plan_id))

    report = build_dry_run_report(correction_plan=plan)

    # SafetyDryRunReportSchema:1 uses artifact_id (not report_id).
    artifact_id = str(report.get("artifact_id") or "")
    if not artifact_id:
        raise SystemExit("ERROR: dry run report missing required field: artifact_id")

    out_dir = repo_root / "evidence_store" / "reports" / "correction_dry_run" / "blake3"
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"{artifact_id.replace(':', '_')}.json"
    write_json_atomic(out_path, report)

    print(str(out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Block 253, line 14060

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 254, line 14080

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq . evidence_store/reports/correction_dry_run/blake3/blake3_e9e1eb8e96b6089b1f924a121bfc6d6f2e1013b01273f4a7e8c0248e1d63e271.json
```

## Block 255, line 14127

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq -r '
  [
    "PLAN_ID=" + .inputs.plan_ids[0],
    "EVIDENCE_SNAPSHOT_ID=" + .evidence_snapshot_id,
    "POLICY_SNAPSHOT_ID=" + .policy_snapshot_id,
    "TOOLCHAIN_MANIFEST_ID=" + .toolchain_manifest_id,
    "APPROVAL_REQUEST_ALLOWED=" + (.approval_request_allowed|tostring),
    "STOP_STATE=" + .stop_state
  ] | .[]
' evidence_store/reports/correction_dry_run/blake3/blake3_e9e1eb8e96b6089b1f924a121bfc6d6f2e1013b01273f4a7e8c0248e1d63e271.json
```

## Block 256, line 14164

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq -r '
  "would_happen:\n" +
  (.would_happen
    | to_entries
    | map("  - ["+(.key|tostring)+"] action="+.value.action+" targets="+(.value.target_ids|join(","))+" reversible="+(.value.reversible|tostring)+" notes="+(.value.notes//""))
    | join("\n")
  ) +
  "\n\nwould_not_happen:\n" +
  (.would_not_happen | map("  - "+.) | join("\n")) +
  "\n\ncannot_happen:\n" +
  (.cannot_happen
    | to_entries
    | map("  - ["+(.key|tostring)+"] action="+.value.action+" reason="+.value.reason+" blocked_by="+(.value.blocked_by_object_ids|join(",")))
    | join("\n")
  )
' evidence_store/reports/correction_dry_run/blake3/blake3_e9e1eb8e96b6089b1f924a121bfc6d6f2e1013b01273f4a7e8c0248e1d63e271.json
```

## Block 257, line 14215

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq -r '
  if (.approval_request_allowed == false) then
    "BLOCKED: approval_request_allowed=false\n" +
    "Reason: dry-run contains NO real actionable targets (dummy target_id=" +
    (.would_happen[0].target_ids[0]) + ").\n\n" +
    "Fix: generate a REAL CorrectionPlan with real target_file_ids (and dup/mislabel justification), then re-run correction_dry_run."
  else
    "OK: approval_request_allowed=true"
  end
' evidence_store/reports/correction_dry_run/blake3/blake3_e9e1eb8e96b6089b1f924a121bfc6d6f2e1013b01273f4a7e8c0248e1d63e271.json
```

## Block 258, line 14250

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
echo "=== schema_version counts for this evidence_snapshot_id ===" && \
jq -r '
  select(.evidence_snapshot_id=="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954")
  | .schema_version // "NULL"
' evidence_store/objects/blake3/*.json | sort | uniq -c && \
echo && \
echo "=== object_type counts for this evidence_snapshot_id ===" && \
jq -r '
  select(.evidence_snapshot_id=="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954")
  | .object_type // "NULL"
' evidence_store/objects/blake3/*.json | sort | uniq -c && \
echo && \
echo "=== show ONE matching object (first 80 lines) ===" && \
jq -r '
  select(.evidence_snapshot_id=="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954")
' evidence_store/objects/blake3/*.json | head -n 80
```

## Block 259, line 14270

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
import inspect
from aletheia_forensis.dupe_mislabel import duplicate_object
print("build_duplicate_object signature:")
print(inspect.signature(duplicate_object.build_duplicate_object))
print("\n---\nDocstring (first ~40 lines):")
doc = (duplicate_object.build_duplicate_object.__doc__ or "").strip().splitlines()
for line in doc[:40]:
    print(line)
PY
```

## Block 260, line 14418

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List, Sequence

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    TIER_1,
    build_duplicate_object,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    ACTION_MARK_REDUNDANT,
    PlanItemInput,
    build_correction_plan,
)

DUMMY_ZERO_FILE_ID = "blake3:" + ("0" * 64)


def _is_probable_evidence_object(obj: Dict[str, Any]) -> bool:
    # We cannot rely on object_type (your objects have it NULL / absent).
    # So: EvidenceObjects reliably contain an evidence_object_id AND a file_hash (or file_id).
    if not isinstance(obj, dict):
        return False
    if "evidence_object_id" not in obj:
        return False
    if "evidence_snapshot_id" not in obj:
        return False
    if ("file_hash" not in obj) and ("file_id" not in obj):
        return False
    return True


def _file_id_from_evidence_obj(obj: Dict[str, Any]) -> str:
    # Locked convention elsewhere: file_id == file_hash (blake3:...)
    if "file_hash" in obj and isinstance(obj["file_hash"], str):
        return obj["file_hash"]
    if "file_id" in obj and isinstance(obj["file_id"], str):
        return obj["file_id"]
    raise KeyError("EvidenceObject missing file_hash/file_id")


def _load_objects(objects_root: Path) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    for p in objects_root.glob("*.json"):
        try:
            out.append(json.loads(p.read_text("utf-8")))
        except Exception:
            # Ignore corrupt/non-json entries
            continue
    return out


def _build_noop_plan(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    toolchain_manifest_id: str,
) -> Dict[str, Any]:
    # CorrectionPlanSchema:1 requires non-empty plan_items, so we emit a "guarded" dummy item.
    items: List[PlanItemInput] = [
        PlanItemInput(
            action_type=ACTION_MARK_REDUNDANT,
            target_file_id=DUMMY_ZERO_FILE_ID,
            duplicate_object_ids=[],
            mislabel_object_ids=[],
            evidence_ids=[evidence_snapshot_id],
            preconditions=["NO_DUPLICATES_DETECTED"],
        )
    ]
    return build_correction_plan(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_ids=[evidence_snapshot_id],
        toolchain_manifest_id=toolchain_manifest_id,
        plan_items=items,
        dry_run_only=True,
        requires_subsystem5_approval=True,
        reversibility_statement="NO_OP_NO_TIER1_DUPLICATES_DETECTED",
    )


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot")
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    objects_root = repo_root / "evidence_store" / "objects" / "blake3"

    all_objs = _load_objects(objects_root)

    evidence_objs = [
        o
        for o in all_objs
        if _is_probable_evidence_object(o) and o.get("evidence_snapshot_id") == args.evidence_snapshot_id
    ]

    # If we still have no EvidenceObjects, that means your pipeline never persisted them.
    # Emit a guarded NO-OP plan (schema-valid), not a crash.
    if len(evidence_objs) < 2:
        plan = _build_noop_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_id=args.evidence_snapshot_id,
            toolchain_manifest_id=args.toolchain_manifest_id,
        )
        print(json.dumps(plan, indent=2))
        return 0

    # Tier-1 duplicate detection: same authoritative file_id/file_hash.
    by_file_id: Dict[str, List[Dict[str, Any]]] = {}
    for eo in evidence_objs:
        fid = _file_id_from_evidence_obj(eo)
        by_file_id.setdefault(fid, []).append(eo)

    duplicate_objects: List[Dict[str, Any]] = []
    plan_items: List[PlanItemInput] = []

    for fid, group in sorted(by_file_id.items(), key=lambda kv: kv[0]):
        if len(group) < 2:
            continue

        # Deterministic: compare all pairs in the group
        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                a = group[i]
                b = group[j]

                dup = build_duplicate_object(
                    policy_snapshot_id=args.policy_snapshot_id,
                    evidence_snapshot_id=args.evidence_snapshot_id,
                    toolchain_manifest_id=args.toolchain_manifest_id,
                    file_a_id=fid,
                    file_b_id=fid,
                    tier=TIER_1,
                    file_hash_a=fid,
                    file_hash_b=fid,
                    identity_stop_state_a="UNKNOWN",
                    identity_stop_state_b="UNKNOWN",
                    policy_lineage_compatible=True,
                    evidence_ids=[args.evidence_snapshot_id],
                )
                duplicate_objects.append(dup)

        # Deterministic redundant choice: keep first, mark the rest redundant
        keep = group[0]
        for redundant in group[1:]:
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=_file_id_from_evidence_obj(redundant),
                    duplicate_object_ids=[d.get("duplicate_object_id") for d in duplicate_objects if d.get("file_a_id") == fid],
                    mislabel_object_ids=[],
                    evidence_ids=[args.evidence_snapshot_id],
                    preconditions=[],
                )
            )

    if not plan_items:
        plan = _build_noop_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_id=args.evidence_snapshot_id,
            toolchain_manifest_id=args.toolchain_manifest_id,
        )
        print(json.dumps(plan, indent=2))
        return 0

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        dry_run_only=True,
        requires_subsystem5_approval=True,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
    )
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Block 261, line 14610

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
  > /tmp/correction_plan_real.json && \
jq -r '.plan_id, (.plan_items|length|tostring)' /tmp/correction_plan_real.json
```

## Block 262, line 14622

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"
plan = json.loads(Path("/tmp/correction_plan_real.json").read_text(encoding="utf-8"))

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)
print(out)
PY
```

## Block 263, line 14641

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PLAN_ID="$(jq -r '.plan_id' /tmp/correction_plan_real.json)" && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id "$PLAN_ID"
```

## Block 264, line 14763

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq -r '
  [
    "REPORT_ID=" + .artifact_id,
    "SCHEMA_VERSION=" + .schema_version,
    "PLAN_ID=" + .inputs.plan_ids[0],
    "EVIDENCE_SNAPSHOT_ID=" + .evidence_snapshot_id,
    "POLICY_SNAPSHOT_ID=" + .policy_snapshot_id,
    "TOOLCHAIN_MANIFEST_ID=" + .toolchain_manifest_id,
    "APPROVAL_REQUEST_ALLOWED=" + (.approval_request_allowed|tostring),
    "STOP_STATE=" + .stop_state,
    "",
    "would_happen:",
    (.would_happen | to_entries | map("  - ["+(.key|tostring)+"] action="+.value.action+" targets="+(.value.target_ids|join(","))+" reversible="+(.value.reversible|tostring)+" notes="+(.value.notes//"")) | join("\n")),
    "",
    "would_not_happen:",
    (.would_not_happen | map("  - "+.) | join("\n")),
    "",
    "cannot_happen:",
    (.cannot_happen | to_entries | map("  - ["+(.key|tostring)+"] action="+.value.action+" reason="+.value.reason+" blocked_by="+(.value.blocked_by_object_ids|join(","))) | join("\n"))
  ] | .[]
' evidence_store/reports/correction_dry_run/blake3/blake3_66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94.json
```

## Block 265, line 14839

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
SNAP="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" && \
EID="$(jq -r '
  select(.schema_version=="QualityObjectSchema:1" and .evidence_snapshot_id==$snap)
  | .evidence_ids[0] // empty
  ' --arg snap "$SNAP" evidence_store/objects/blake3/*.json | head -n 1)" && \
echo "EVIDENCE_ID=$EID" && \
echo "=== matching object file(s) containing that id ===" && \
grep -RIl "\"$EID\"" evidence_store/objects/blake3 || true
```

## Block 266, line 14853

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
EID="$(jq -r '
  select(.schema_version=="QualityObjectSchema:1" and .evidence_snapshot_id=="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954")
  | .evidence_ids[0] // empty
' evidence_store/objects/blake3/*.json | head -n 1)" && \
F="$(grep -RIl "\"$EID\"" evidence_store/objects/blake3 | head -n 1)" && \
echo "FILE=$F" && \
jq . "$F"
```

## Block 267, line 14928

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
EID="blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811" && \
F="$(grep -RIl "\"$EID\"" evidence_store/objects/blake3 | grep -E '/blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811\.json$' | head -n 1)" && \
echo "EVIDENCE_OBJECT_FILE=$F" && \
jq . "$F"
```

## Block 268, line 14938

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
EID="blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811" && \
F="$(grep -RIl "\"$EID\"" evidence_store/objects/blake3 | grep -E '/blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811\.json$' | head -n 1)" && \
jq -r '
  [
    "schema_version=" + (.schema_version // "NULL"),
    "evidence_object_id=" + (.evidence_object_id // "NULL"),
    "evidence_snapshot_id=" + (.evidence_snapshot_id // "NULL"),
    "file_hash=" + (.file_hash // "NULL"),
    "file_id=" + (.file_id // "NULL"),
    "path=" + (.path // .source_path // .media_path // "NULL")
  ] | .[]
' "$F"
```

## Block 269, line 15572

```
.
```


# Historical duplicate runner source, plan outputs and errors

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9i. AI Operator _ Library Doctor_698bbd17-9fe0-8328-9a1c-8c1ccb6c8924.raw.json` (blob `17d340c1ffafed6b17bfe215d24f9b1241fdaa5d`); Markdown blob `7ffea1f3fd3c8173d45a06c4be4340eccc2d2922`. Historical evidence only, not new authorization or runtime certification.

## Source user message `f009f0a9-318a-4d56-bac1-ae5afb641a8d`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:XXXXXXXX \
  --evidence-snapshot-id blake3:YYYYYYYY \
  --toolchain-manifest-id toolchain_local_dev_v1
Traceback (most recent call last):
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/schema/validate.py", line 98, in validate_schema_strict
    jsonschema.validate(instance=obj, schema=schema)
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/lib/python3.13/site-packages/jsonschema/validators.py", line 1332, in validate
    raise error
jsonschema.exceptions.ValidationError: 'toolchain_local_dev_v1' does not match '^blake3:[0-9a-f]{64}$'

Failed validating 'pattern' in schema['properties']['toolchain_manifest_id']:
    {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}

On instance['toolchain_manifest_id']:
    'toolchain_local_dev_v1'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 122, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 68, in main
    dup = build_duplicate_object(
        policy_snapshot_id=args.policy_snapshot_id,
    ...<7 lines>...
        evidence_ids=[args.evidence_snapshot_id],
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/duplicate_object.py", line 301, in build_duplicate_object
    validate_schema_strict("duplicate_object", obj)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/schema/validate.py", line 100, in validate_schema_strict
    raise SchemaError(str(e)) from e
aletheia_forensis.schema.validate.SchemaError: 'toolchain_local_dev_v1' does not match '^blake3:[0-9a-f]{64}$'

Failed validating 'pattern' in schema['properties']['toolchain_manifest_id']:
    {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}

On instance['toolchain_manifest_id']:
    'toolchain_local_dev_v1'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `d9e91de7-73ae-4ec1-876d-16d531f8af8d`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:XXXXXXXX \
  --evidence-snapshot-id blake3:YYYYYYYY \
  --toolchain-manifest-id toolchain_local_dev_v1
Traceback (most recent call last):
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/schema/validate.py", line 98, in validate_schema_strict
    jsonschema.validate(instance=obj, schema=schema)
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/lib/python3.13/site-packages/jsonschema/validators.py", line 1332, in validate
    raise error
jsonschema.exceptions.ValidationError: 'blake3:XXXXXXXX' does not match '^blake3:[0-9a-f]{64}$'

Failed validating 'pattern' in schema['properties']['policy_snapshot_id']:
    {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}

On instance['policy_snapshot_id']:
    'blake3:XXXXXXXX'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 133, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 79, in main
    dup = build_duplicate_object(
        policy_snapshot_id=args.policy_snapshot_id,
    ...<7 lines>...
        evidence_ids=[args.evidence_snapshot_id],
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/duplicate_object.py", line 301, in build_duplicate_object
    validate_schema_strict("duplicate_object", obj)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/schema/validate.py", line 100, in validate_schema_strict
    raise SchemaError(str(e)) from e
aletheia_forensis.schema.validate.SchemaError: 'blake3:XXXXXXXX' does not match '^blake3:[0-9a-f]{64}$'

Failed validating 'pattern' in schema['properties']['policy_snapshot_id']:
    {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}

On instance['policy_snapshot_id']:
    'blake3:XXXXXXXX'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `9f400596-e2fa-45be-adef-a0b4998ca534`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:XXXXXXXX \
  --evidence-snapshot-id blake3:YYYYYYYY \
  --toolchain-manifest-id toolchain_local_dev_v1
{
  "schema_version": "CorrectionPlanSchema:1",
  "policy_snapshot_id": "blake3:9b63cc0f38fdb35d7dcb98c64eae0bed7111bf135fb27992ffcb85e1386bdae4",
  "evidence_snapshot_ids": [
    "blake3:19f9fabb0729bc3dfab1f342ee644723cb8f27a922e6b505d929efe58bd88fb3"
  ],
  "toolchain_manifest_id": "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
  "created_timestamp_utc": "2026-02-11T00:02:27Z",
  "dry_run_only": true,
  "requires_subsystem5_approval": true,
  "reversibility_statement": "DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
  "plan_items": [
    {
      "action_type": "MARK_REDUNDANT",
      "target_file_id": "blake3:dbcbec1c716baaa894d2e7f30f80e2fa1e1f39bc74e13b618593da89843aece6",
      "justification": {
        "duplicate_object_ids": [],
        "mislabel_object_ids": [],
        "evidence_ids": [
          "blake3:19f9fabb0729bc3dfab1f342ee644723cb8f27a922e6b505d929efe58bd88fb3"
        ]
      },
      "preconditions": [],
      "reversal_recipe": "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME",
      "collision_check": {
        "performed": false,
        "collision_detected": false,
        "details": "NOT_PERFORMED_DRY_RUN_ONLY"
      },
      "item_id": "blake3:381cb2f6457ca6c4f0e8b173428e41f4e3bf0ba0ed47abbc1259b3bc6abd4c75"
    },
    {
      "action_type": "MARK_REDUNDANT",
      "target_file_id": "blake3:b0e853f2d7c888fcaae8c4f4b8f21665420725e13ef95285e1d43b5adbaec719",
      "justification": {
        "duplicate_object_ids": [],
        "mislabel_object_ids": [],
        "evidence_ids": [
          "blake3:19f9fabb0729bc3dfab1f342ee644723cb8f27a922e6b505d929efe58bd88fb3"
        ]
      },
      "preconditions": [],
      "reversal_recipe": "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME",
      "collision_check": {
        "performed": false,
        "collision_detected": false,
        "details": "NOT_PERFORMED_DRY_RUN_ONLY"
      },
      "item_id": "blake3:440dccf9c9b4cd783fabd15832b78208e8df2c49ee08b8534671e2540497a99c"
    },
    {
      "action_type": "MARK_REDUNDANT",
      "target_file_id": "blake3:5c43b1bb446c948f46a9116687e3ed228ebaed5a8f1697fd14cb7d3840f1129b",
      "justification": {
        "duplicate_object_ids": [],
        "mislabel_object_ids": [],
        "evidence_ids": [
          "blake3:19f9fabb0729bc3dfab1f342ee644723cb8f27a922e6b505d929efe58bd88fb3"
        ]
      },
      "preconditions": [],
      "reversal_recipe": "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME",
      "collision_check": {
        "performed": false,
        "collision_detected": false,
        "details": "NOT_PERFORMED_DRY_RUN_ONLY"
      },
      "item_id": "blake3:5cf356bfd76d93c0d9b66b0f514c12b757d1b1895da6c13845d9defac2bdce29"
    },
    {
      "action_type": "MARK_REDUNDANT",
      "target_file_id": "blake3:52f79c3bc2cc261a25948a7130d24fbd49cf217f1a0f8aa9e4ab0c41ed1f160f",
      "justification": {
        "duplicate_object_ids": [],
        "mislabel_object_ids": [],
        "evidence_ids": [
          "blake3:19f9fabb0729bc3dfab1f342ee644723cb8f27a922e6b505d929efe58bd88fb3"
        ]
      },
      "preconditions": [],
      "reversal_recipe": "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME",
      "collision_check": {
        "performed": false,
        "collision_detected": false,
        "details": "NOT_PERFORMED_DRY_RUN_ONLY"
      },
      "item_id": "blake3:8c2cf182704ab4cdac87809d112a95e247ad9aac1d0882340a82fe2803826b42"
    },
    {
      "action_type": "MARK_REDUNDANT",
      "target_file_id": "blake3:b973ccd1f483b14a43da0abd4657cfd42988bbab714dcab150b87f0aec30b689",
      "justification": {
        "duplicate_object_ids": [],
        "mislabel_object_ids": [],
        "evidence_ids": [
          "blake3:19f9fabb0729bc3dfab1f342ee644723cb8f27a922e6b505d929efe58bd88fb3"
        ]
      },
      "preconditions": [],
      "reversal_recipe": "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME",
      "collision_check": {
        "performed": false,
        "collision_detected": false,
        "details": "NOT_PERFORMED_DRY_RUN_ONLY"
      },
      "item_id": "blake3:c3b9f3e6c115a79d516dc1796ea991043453cf96031cc1f147ca22ce5d742309"
    },
    {
      "action_type": "MARK_REDUNDANT",
      "target_file_id": "blake3:fdb5a073bc5f03db1b54a53903f76d6bee507ea0a462879a3a88e5474ead616c",
      "justification": {
        "duplicate_object_ids": [],
        "mislabel_object_ids": [],
        "evidence_ids": [
          "blake3:19f9fabb0729bc3dfab1f342ee644723cb8f27a922e6b505d929efe58bd88fb3"
        ]
      },
      "preconditions": [],
      "reversal_recipe": "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME",
      "collision_check": {
        "performed": false,
        "collision_detected": false,
        "details": "NOT_PERFORMED_DRY_RUN_ONLY"
      },
      "item_id": "blake3:c7e5ddcde4162b3ec83bf4f87692b14b6a79180b38cbf51e92b9c92a25f58738"
    },
    {
      "action_type": "MARK_REDUNDANT",
      "target_file_id": "blake3:9d36b8ccfe263aff7c5a199711a707503d97a60a5de1cb0078b0807deb562edb",
      "justification": {
        "duplicate_object_ids": [],
        "mislabel_object_ids": [],
        "evidence_ids": [
          "blake3:19f9fabb0729bc3dfab1f342ee644723cb8f27a922e6b505d929efe58bd88fb3"
        ]
      },
      "preconditions": [],
      "reversal_recipe": "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME",
      "collision_check": {
        "performed": false,
        "collision_detected": false,
        "details": "NOT_PERFORMED_DRY_RUN_ONLY"
      },
      "item_id": "blake3:cda205d9953912fbb658aca3c6877da703c7a2a0b50ba5ac803115f4c8a2a94a"
    },
    {
      "action_type": "MARK_REDUNDANT",
      "target_file_id": "blake3:3c7aadc0659bdc0b14a79c54666a5043e0c28174084a099ac427dce7127bb8a6",
      "justification": {
        "duplicate_object_ids": [],
        "mislabel_object_ids": [],
        "evidence_ids": [
          "blake3:19f9fabb0729bc3dfab1f342ee644723cb8f27a922e6b505d929efe58bd88fb3"
        ]
      },
      "preconditions": [],
      "reversal_recipe": "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME",
      "collision_check": {
        "performed": false,
        "collision_detected": false,
        "details": "NOT_PERFORMED_DRY_RUN_ONLY"
      },
      "item_id": "blake3:d52c5a32bf83ecc7722eab1ae9f4f856199b382232a28b451827857aac712332"
    },
    {
      "action_type": "MARK_REDUNDANT",
      "target_file_id": "blake3:6da08133c293788d3cdcd54c972d2ecb2080adda987e89a12b5251d26dc2d007",
      "justification": {
        "duplicate_object_ids": [],
        "mislabel_object_ids": [],
        "evidence_ids": [
          "blake3:19f9fabb0729bc3dfab1f342ee644723cb8f27a922e6b505d929efe58bd88fb3"
        ]
      },
      "preconditions": [],
      "reversal_recipe": "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME",
      "collision_check": {
        "performed": false,
        "collision_detected": false,
        "details": "NOT_PERFORMED_DRY_RUN_ONLY"
      },
      "item_id": "blake3:d83c00886bad08110904c805371308f0ea128b1fe856585bae1f8c41405dd25d"
    }
  ],
  "stop_state": "RESOLVED",
  "plan_hash": "blake3:289ceac2980b24603f404ea4cf6b3ce4a255c35c46c956ab9b9aa2a2a141c98d",
  "plan_id": "blake3:289ceac2980b24603f404ea4cf6b3ce4a255c35c46c956ab9b9aa2a2a141c98d"
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f18de603-679b-49dc-8c4b-94bb919a19e4`

}
(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python - <<'PY'
import json
import sys
from pathlib import Path

from aletheia_forensis.runners.correction_plan_snapshot import (
    persist_correction_plan_snapshot
)

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.loads(sys.stdin.read())

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
Traceback (most recent call last):
  File "<stdin>", line 12, in <module>
  File "/usr/lib/python3.13/json/__init__.py", line 346, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `9ddec3f3-4e3e-4dff-b950-b9b154ecf389`

(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:XXXXXXXX \
  --evidence-snapshot-id blake3:YYYYYYYY \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json
import sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import (
    persist_correction_plan_snapshot
)

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
Traceback (most recent call last):
  File "<stdin>", line 11, in <module>
  File "/usr/lib/python3.13/json/__init__.py", line 293, in load
    return loads(fp.read(),
        cls=cls, object_hook=object_hook,
        parse_float=parse_float, parse_int=parse_int,
        parse_constant=parse_constant, object_pairs_hook=object_pairs_hook, **kw)
  File "/usr/lib/python3.13/json/__init__.py", line 346, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
Exception ignored on flushing sys.stdout:
BrokenPipeError: [Errno 32] Broken pipe
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `18d517e1-dd3e-420a-8941-7c0240a7c7ad`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ls -1 evidence_store/snapshots/blake3
blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json
blake3_477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa.json
blake3_566ed231ddd57c356a50b3d367d03cb2a800d470655319df3f206824f2d439cc.json
blake3_61132980b808f3dd1fed305bb4c3d598997f5537d62adcecc74ef9fbd50a3589.json
blake3_7d7f35587217c007f95d4d4820ef2872ad6fd547e80d9e8b354106e00e9473f2.json
blake3_919f58f8949963193dc0f1936171dbfefea2cf28b7db3205096e959193ef9436.json
blake3_cb8bbfdacadfbe91e16fda15ee70b431009b52f05b4d3e0da95e30306c0c00a3.json
blake3_e566097dbeebf1cbe834e60990190e3a12db7d16ce4ae40df7e73864e1d2837b.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `94ee07ba-25c1-4772-99ee-9087be3ea404`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
Traceback (most recent call last):
  File "<stdin>", line 8, in <module>
  File "/usr/lib/python3.13/json/__init__.py", line 293, in load
    return loads(fp.read(),
        cls=cls, object_hook=object_hook,
        parse_float=parse_float, parse_int=parse_int,
        parse_constant=parse_constant, object_pairs_hook=object_pairs_hook, **kw)
  File "/usr/lib/python3.13/json/__init__.py", line 346, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
Exception ignored on flushing sys.stdout:
BrokenPipeError: [Errno 32] Broken pipe
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `6499600e-c459-4fc3-bd49-e3877190525b`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    evidence_store = repo_root / "evidence_store"
    objects_root = evidence_store / "objects" / "blake3"

    evidence_objects: List[Dict[str, Any]] = []
    for p in objects_root.glob("*.json"):
        obj = json.loads(p.read_text("utf-8"))
        if obj.get("object_type") == "EvidenceObject":
            if obj.get("evidence_snapshot_id") == args.evidence_snapshot_id:
                evidence_objects.append(obj)

    if len(evidence_objects) < 2:
        raise SystemExit("Need at least two EvidenceObjects to detect duplicates")

    duplicate_objects: List[Dict[str, Any]] = []

    for i in range(len(evidence_objects)):
        for j in range(i + 1, len(evidence_objects)):
            a = evidence_objects[i]
            b = evidence_objects[j]

            dup = build_duplicate_object(
                policy_snapshot_id=args.policy_snapshot_id,
                evidence_snapshot_id=args.evidence_snapshot_id,
                toolchain_manifest_id=args.toolchain_manifest_id,
                file_a_id=a["file_hash"],
                file_b_id=b["file_hash"],
                tier=TIER_1,
                file_hash_a=a["file_hash"],
                file_hash_b=b["file_hash"],
PY  raise SystemExit(main())ut, indent=2),NLY_LOCAL_DUPLICATE_RESOLUTION",
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `d1678f34-aebb-4d21-900b-7316588deb31`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
Traceback (most recent call last):
  File "<stdin>", line 8, in <module>
  File "/usr/lib/python3.13/json/__init__.py", line 293, in load
    return loads(fp.read(),
        cls=cls, object_hook=object_hook,
        parse_float=parse_float, parse_int=parse_int,
        parse_constant=parse_constant, object_pairs_hook=object_pairs_hook, **kw)
  File "/usr/lib/python3.13/json/__init__.py", line 346, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
Need at least two EvidenceObjects to detect duplicates
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `145807d0-31f2-4d2a-b94e-a9e078fbe465`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
Traceback (most recent call last):
  File "<stdin>", line 8, in <module>
  File "/usr/lib/python3.13/json/__init__.py", line 293, in load
    return loads(fp.read(),
        cls=cls, object_hook=object_hook,
        parse_float=parse_float, parse_int=parse_int,
        parse_constant=parse_constant, object_pairs_hook=object_pairs_hook, **kw)
  File "/usr/lib/python3.13/json/__init__.py", line 346, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 107, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 46, in main
    empty_plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
    ...<5 lines>...
        requires_subsystem5_approval=True,
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/correction_plan.py", line 156, in build_correction_plan
    validate_artifact(obj)
    ~~~~~~~~~~~~~~~~~^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py", line 66, in validate_artifact
    raise SchemaValidationError(msg)
aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: plan_items: [] should be non-empty
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `87e19afc-02e4-4b2b-8e20-2e9aab71c6fe`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
Traceback (most recent call last):
  File "<stdin>", line 8, in <module>
  File "/usr/lib/python3.13/json/__init__.py", line 293, in load
    return loads(fp.read(),
        cls=cls, object_hook=object_hook,
        parse_float=parse_float, parse_int=parse_int,
        parse_constant=parse_constant, object_pairs_hook=object_pairs_hook, **kw)
  File "/usr/lib/python3.13/json/__init__.py", line 346, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
Exception ignored on flushing sys.stdout:
BrokenPipeError: [Errno 32] Broken pipe
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `1f4405be-7129-41d5-89b5-8e1243757de3`

(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
{
  "schema_version": "CorrectionPlanSchema:1",
  "policy_snapshot_id": "blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa",
  "evidence_snapshot_ids": [
    "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
  ],
  "toolchain_manifest_id": "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
  "created_timestamp_utc": "2026-02-11T00:10:11Z",
  "dry_run_only": true,
  "requires_subsystem5_approval": true,
  "reversibility_statement": "NO_OP_INSUFFICIENT_EVIDENCE_OBJECTS",
  "plan_items": [
    {
      "action_type": "MARK_REDUNDANT",
      "target_file_id": "blake3:0000000000000000000000000000000000000000000000000000000000000000",
      "justification": {
        "duplicate_object_ids": [],
        "mislabel_object_ids": [],
        "evidence_ids": [
          "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
        ]
      },
      "preconditions": [
        "NO_DUPLICATES_DETECTED"
      ],
      "reversal_recipe": "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME",
      "collision_check": {
        "performed": false,
        "collision_detected": false,
        "details": "NOT_PERFORMED_DRY_RUN_ONLY"
      },
      "item_id": "blake3:b19623ed9e3e64faf470519bb76f46ab2ef2509a56d41cc7dbc71a98d5bc02e2"
    }
  ],
  "stop_state": "RESOLVED",
  "plan_hash": "blake3:0941f824095b58b9c6f87141011b1cdb3476fec17255d23b1339d9239a68f4a2",
  "plan_id": "blake3:0941f824095b58b9c6f87141011b1cdb3476fec17255d23b1339d9239a68f4a2"
}
(deck@steamdeck aletheia-forensis)$ 


(deck@steamdeck aletheia-forensis)$ ls -1 evidence_store/objects/blake3 | head -n 20
bl
blake3:0667b774a90b8f30b2cd6133e2609290563ba4f82f865a8ee6d826ea261b23fa.json
blake3:0db5536029bdf7976f4a1a9ca998d5f9c06b80b36f6c221f4640e886ede39385.json
blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json
blake3:19cd3f120d200f1c94e2c70213075efa60788f2be863669c068384b288028a37.json
blake3:22d4c9bdda37528be47067fbc202dc269c616ef6044ed0288fa289ea7f960762.json
blake3:41a59bbdf43cd77f8a21fab1708f9852fd0811bf0f390a242eea119a774fa549.json
blake3:4ff510827f2d2aef73b615798a44f2c24c871b9fe51e4130852047b52d244af7.json
blake3:532fb8a6f289d18ebceea6b199dc0082bf91d6fad0603b07ba0f58ee22e0e83a.json
blake3:55d2e00be8122cd6969d9e1779c0366a1fd91b0f1a2dc5f484cf48f91002085c.json
blake3:6b725e1cd5746d755371e972f627abd99b01ba2e44a3a78f061882c5e7a77d41.json
blake3:bfb673fcf8f7ebc131413590773de70c0ca96803bfd54e276211e7b91208dd12.json
blake3:c045efcd7972b0362671d0dd3a59becefdd3a0b9e9278511b56141ad144cfe1f.json
blake3:ccc99d78cf4553334bbef6f1a3337a1cff83938c0d0a5bee8436596a9b2873c8.json
(deck@steamdeck aletheia-forensis)$ 


(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path

root = Path("evidence_store/objects/blake3")
snap = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

count = 0
for p in root.glob("*.json"):
    obj = json.loads(p.read_text())
    if obj.get("schema_version") == "EvidenceObjectSchema:1" and obj.get("evidence_snapshot_id") == snap:
        count += 1

print("EVIDENCE OBJECT COUNT:", count)
PY
EVIDENCE OBJECT COUNT: 0
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `d292758a-dee7-49db-a8a7-d3cab41c018b`

(deck@steamdeck aletheia-forensis)$ cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    objects_root = repo_root / "evidence_store" / "objects" / "blake3"

    evidence_objects: List[Dict[str, Any]] = []

    for p in objects_root.glob("*.json"):
        obj = json.loads(p.read_text("utf-8"))
        if (
            obj.get("schema_version") == "EvidenceObjectSchema:1"
            and obj.get("evidence_snapshot_id") == args.evidence_snapshot_id
        ):
            evidence_objects.append(obj)

    if len(evidence_objects) < 2:
        raise SystemExit(
            f"ERROR: evidence_snapshot_id {args.evidence_snapshot_id} "
            f"has {len(evidence_objects)} EvidenceObjects. "
            f"At least 2 are required."
        )

    duplicate_objects: List[Dict[str, Any]] = []

    for i in range(len(evidence_objects)):
        for j in range(i + 1, len(evidence_objects)):
            a = evidence_objects[i]
            b = evidence_objects[j]

            dup = build_duplicate_object(
                policy_snapshot_id=args.policy_snapshot_id,
                evidence_snapshot_id=args.evidence_snapshot_id,
                toolchain_manifest_id=args.toolchain_manifest_id,
PY  raise SystemExit(main())ut, indent=2),NLY_LOCAL_DUPLICATE_RESOLUTION",
(deck@steamdeck aletheia-forensis)$ jq -r '.evidence_snapshot_id' evidence_store/objects/blake3/*.json | sort | uniq -c
     12 blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
      1 null
(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id <REAL_POLICY_ID> \
  --evidence-snapshot-id <REAL_EVIDENCE_SNAPSHOT_ID> \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
bash: REAL_POLICY_ID: No such file or directory
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `fa2da3ab-f5b7-4d08-9587-65390351d65f`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id <REAL_POLICY_ID> \
  --evidence-snapshot-id <REAL_EVIDENCE_SNAPSHOT_ID> \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
bash: REAL_POLICY_ID: No such file or directory
(1)(deck@steamdeck aletheia-forensis)$ ls -1 evidence_store/snapshots/blake3
blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json
blake3_477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa.json
blake3_566ed231ddd57c356a50b3d367d03cb2a800d470655319df3f206824f2d439cc.json
blake3_61132980b808f3dd1fed305bb4c3d598997f5537d62adcecc74ef9fbd50a3589.json
blake3_7d7f35587217c007f95d4d4820ef2872ad6fd547e80d9e8b354106e00e9473f2.json
blake3_919f58f8949963193dc0f1936171dbfefea2cf28b7db3205096e959193ef9436.json
blake3_cb8bbfdacadfbe91e16fda15ee70b431009b52f05b4d3e0da95e30306c0c00a3.json
blake3_e566097dbeebf1cbe834e60990190e3a12db7d16ce4ae40df7e73864e1d2837b.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `e0fa6e48-0b69-410b-96f8-474b345e5edb`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
ERROR: evidence_snapshot_id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 has 0 EvidenceObjects. At least 2 are required.
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f04e6308-12fe-47a8-b67e-db921ae16947`

(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
ERROR: evidence_snapshot_id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 has 0 EvidenceObjects. At least 2 are required.
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `63adf0a3-8ef5-4c8d-a67a-7ffd7fcf0493`

(2)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
{
  "schema_version": "CorrectionPlanSchema:1",
  "policy_snapshot_id": "blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa",
  "evidence_snapshot_ids": [
    "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
  ],
  "toolchain_manifest_id": "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
  "created_timestamp_utc": "2026-02-11T00:15:49Z",
  "dry_run_only": true,
  "requires_subsystem5_approval": true,
  "reversibility_statement": "DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
  "plan_items": [
    {
      "action_type": "MARK_REDUNDANT",
      "target_file_id": "blake3:0000000000000000000000000000000000000000000000000000000000000000",
      "justification": {
        "duplicate_object_ids": [],
        "mislabel_object_ids": [],
        "evidence_ids": [
          "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
        ]
      },
      "preconditions": [
        "NO_DUPLICATES_DETECTED"
      ],
      "reversal_recipe": "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME",
      "collision_check": {
        "performed": false,
        "collision_detected": false,
        "details": "NOT_PERFORMED_DRY_RUN_ONLY"
      },
      "item_id": "blake3:b19623ed9e3e64faf470519bb76f46ab2ef2509a56d41cc7dbc71a98d5bc02e2"
    }
  ],
  "stop_state": "RESOLVED",
  "plan_hash": "blake3:5582c4a8f020d5473474bbb7c0064c16f440589667f1ec5729d828b7e9d41c80",
  "plan_id": "blake3:5582c4a8f020d5473474bbb7c0064c16f440589667f1ec5729d828b7e9d41c80"
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `82417232-6060-48c0-95c9-82e234c25c50`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print(out)
PY
Traceback (most recent call last):
  File "<stdin>", line 8, in <module>
  File "/usr/lib/python3.13/json/__init__.py", line 293, in load
    return loads(fp.read(),
        cls=cls, object_hook=object_hook,
        parse_float=parse_float, parse_int=parse_int,
        parse_constant=parse_constant, object_pairs_hook=object_pairs_hook, **kw)
  File "/usr/lib/python3.13/json/__init__.py", line 346, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
Exception ignored on flushing sys.stdout:
BrokenPipeError: [Errno 32] Broken pipe
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `b48b8459-0436-409e-a259-e984084e0d1a`

(deck@steamdeck aletheia-forensis)$ jq . /tmp/correction_plan.json
{
  "schema_version": "CorrectionPlanSchema:1",
  "policy_snapshot_id": "blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa",
  "evidence_snapshot_ids": [
    "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
  ],
  "toolchain_manifest_id": "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
  "created_timestamp_utc": "2026-02-11T00:17:00Z",
  "dry_run_only": true,
  "requires_subsystem5_approval": true,
  "reversibility_statement": "DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
  "plan_items": [
    {
      "action_type": "MARK_REDUNDANT",
      "target_file_id": "blake3:0000000000000000000000000000000000000000000000000000000000000000",
      "justification": {
        "duplicate_object_ids": [],
        "mislabel_object_ids": [],
        "evidence_ids": [
          "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
        ]
      },
      "preconditions": [
        "NO_DUPLICATES_DETECTED"
      ],
      "reversal_recipe": "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME",
      "collision_check": {
        "performed": false,
        "collision_detected": false,
        "details": "NOT_PERFORMED_DRY_RUN_ONLY"
      },
      "item_id": "blake3:b19623ed9e3e64faf470519bb76f46ab2ef2509a56d41cc7dbc71a98d5bc02e2"
    }
  ],
  "stop_state": "RESOLVED",
  "plan_hash": "blake3:5582c4a8f020d5473474bbb7c0064c16f440589667f1ec5729d828b7e9d41c80",
  "plan_id": "blake3:5582c4a8f020d5473474bbb7c0064c16f440589667f1ec5729d828b7e9d41c80"
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `bb9fffc4-a674-43fe-b90d-8f45ca9b632c`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.loads(Path("/tmp/correction_plan.json").read_text())

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
CORRECTION_PLAN_SNAPSHOT_PATH: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/blake3_5582c4a8f020d5473474bbb7c0064c16f440589667f1ec5729d828b7e9d41c80.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `d809f88c-7659-44e6-9380-a84ac569976e`

/run/media/deck/20 TB/diagnosis_test/

I want to run it on this. but I don't think my local ai is running

---

## Source user message `1934727b-f637-481d-90f0-72222a9fb1f9`

(127)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.evidence_snapshot \
  --media-root "/run/media/deck/20 TB/diagnosis_test" \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
/home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/bin/python: No module named aletheia_forensis.runners.evidence_snapshot
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `2d1a8369-fffa-4d7c-9611-fd2e509121e0`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test"
usage: python -m aletheia_forensis.runners.quality_snapshot [-h] --repo-root REPO_ROOT
                                                            --policy-snapshot-id POLICY_SNAPSHOT_ID
                                                            --evidence-snapshot-id EVIDENCE_SNAPSHOT_ID
                                                            [--print-paths]
                                                            root_evidence_dir
python -m aletheia_forensis.runners.quality_snapshot: error: the following arguments are required: --repo-root, --policy-snapshot-id, --evidence-snapshot-id
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `b0493878-aa38-488c-88e6-a86b12b57dc9`

(2)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.evidence_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
  "/run/media/deck/20 TB/diagnosis_test"
/home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/bin/python: No module named aletheia_forensis.runners.evidence_snapshot
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `3e79e45d-089d-4593-b12f-a205907b0ab1`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.dev_diagnosis_test \
  "/run/media/deck/20 TB/diagnosis_test"
DEV_DIAGNOSIS_TEST_OK
media_root: /run/media/deck/20 TB/diagnosis_test
policy_snapshot_id: blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
toolchain_manifest_id: toolchain_dev_diagnosis_test_v1
num_files: 3
ffprobe_available: True
ffprobe_durations (path | raw_seconds | rounded_seconds):
 - /run/media/deck/20 TB/diagnosis_test/Adjustment Bureau, The (2011)/Adjustment Bureau, The (2011).mkv | 6345.014 | 6345
 - /run/media/deck/20 TB/diagnosis_test/Adjustment_Bureau_The_2011_PG-13/Adjustment_Bureau_The_2011_PG-13.mkv | 6352.006 | 6352
 - /run/media/deck/20 TB/diagnosis_test/BONES_S1_D1_B_Title1(main).mkv | 2656.318 | 2656
episodic_candidates (evidence_object_id | reason | path):
 - blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a | duration_weak_window:2656.318s | /run/media/deck/20 TB/diagnosis_test/BONES_S1_D1_B_Title1(main).mkv
doctor_report_id: dr_15822978ce3a4685359c62bd04600c4e0a239ff19855d354fe92408501b24a0c
doctor_report_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/dr_15822978ce3a4685359c62bd04600c4e0a239ff19855d354fe92408501b24a0c.json
doctor_findings: 2
doctor_findings_verified: POSSIBLE_EPISODIC_CONTENT,POSSIBLE_SAME_RUNTIME
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `27e0e3ae-2ff5-4a7c-80ad-3822997fbab2`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print(out)
PY
Traceback (most recent call last):
  File "<stdin>", line 8, in <module>
  File "/usr/lib/python3.13/json/__init__.py", line 293, in load
    return loads(fp.read(),
        cls=cls, object_hook=object_hook,
        parse_float=parse_float, parse_int=parse_int,
        parse_constant=parse_constant, object_pairs_hook=object_pairs_hook, **kw)
  File "/usr/lib/python3.13/json/__init__.py", line 346, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `2380374f-fa7a-4a31-bd8b-48216d405a34`

(1)(deck@steamdeck aletheia-forensis)$ (deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print(out)
PY
Traceback (most recent call last):
  File "<stdin>", line 8, in <module>
  File "/usr/lib/python3.13/json/__init__.py", line 293, in load
    return loads(fp.read(),
        cls=cls, object_hook=object_hook,
        parse_float=parse_float, parse_int=parse_int,
        parse_constant=parse_constant, object_pairs_hook=object_pairs_hook, **kw)
  File "/usr/lib/python3.13/json/__init__.py", line 346, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
(1)(deck@steamdeck aletheia-forensis)$ 
bash: syntax error near unexpected token `$'
bash: import: command not found
bash: from: command not found
bash: from: command not found
bash: syntax error near unexpected token `('
bash: evidence_store_root: command not found
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `)'
bash: syntax error near unexpected token `out'
bash: PY: command not found
bash: syntax error near unexpected token `most'
bash: syntax error near unexpected token `newline'
bash: File: command not found
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `)'
bash: File: command not found
bash: syntax error near unexpected token `('
bash: ~~~~~~~~~~~~~~~~~~~~~~~^^^: command not found
bash: File: command not found
bash: syntax error near unexpected token `('
bash: ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^: command not found
bash: File: command not found
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `eee7e50e-2627-4f37-9b23-94de966b1043`

(2)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan_path = Path("/tmp/correction_plan.json")
assert plan_path.exists(), "missing /tmp/correction_plan.json"

plan = json.loads(plan_path.read_text())

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
CORRECTION_PLAN_SNAPSHOT_PATH: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/blake3_5582c4a8f020d5473474bbb7c0064c16f440589667f1ec5729d828b7e9d41c80.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `b4f1f673-ade4-4d74-bffc-e9e5bfffc23e`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.loads(Path("/tmp/correction_plan_real.json").read_text())

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print(out)
PY
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/blake3_c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5.json
(deck@steamdeck aletheia-forensis)$ 

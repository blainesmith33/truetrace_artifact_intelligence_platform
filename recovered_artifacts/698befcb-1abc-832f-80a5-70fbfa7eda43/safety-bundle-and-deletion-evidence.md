# Actual Safety bundle output and historic deletion record

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9k. AI Operator _ Library Doctor_698befcb-1abc-832f-80a5-70fbfa7eda43.raw.json` (blob `26889e38ec76564cc2e0e2a13cac34046911aca0`); Markdown blob `47fc6516c1b69c8e13ffe17b3f767a31477f16e6`. Historical evidence only, not new authorization or runtime certification.

## Source user message `c00aa33d-97b4-4cd7-b1c3-d882fd23e6a1`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

repo = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

plan_path = repo / "evidence_store/plans/correction_plans/blake3/blake3_e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6.json"
plan = json.loads(plan_path.read_text(encoding="utf-8"))

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
    policy_snapshot_id="blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
    toolchain_manifest_id="blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
)

out_dir = repo / "evidence_store/reports/safety_bundle/blake3"
out_dir.mkdir(parents=True, exist_ok=True)

dry_id = bundle.dry_run_report["artifact_id"].split(":",1)[1]
plan_id = bundle.safety_plan["plan_id"].split(":",1)[1]
apr_id = bundle.approval_request["artifact_id"].split(":",1)[1]

dry_path = out_dir / f"blake3_{dry_id}.dry_run.json"
plan_path2 = out_dir / f"blake3_{plan_id}.safety_plan.json"
apr_path = out_dir / f"blake3_{apr_id}.approval_request.json"

dry_path.write_text(json.dumps(bundle.dry_run_report, indent=2) + "\n", encoding="utf-8")
plan_path2.write_text(json.dumps(bundle.safety_plan, indent=2) + "\n", encoding="utf-8")
apr_path.write_text(json.dumps(bundle.approval_request, indent=2) + "\n", encoding="utf-8")

print("WROTE_DRY_RUN:", dry_path)
print("WROTE_SAFETY_PLAN:", plan_path2)
print("WROTE_APPROVAL_REQUEST:", apr_path)
PY && \
ls -lt evidence_store/reports/safety_bundle/blake3 | head -n 10
> 

---

## Source user message `98bea96c-2ab1-4318-a130-9d1b9e9eb20f`

(130)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

repo = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

plan_path = repo / "evidence_store/plans/correction_plans/blake3/blake3_e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6.json"
plan = json.loads(plan_path.read_text(encoding="utf-8"))

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
    policy_snapshot_id="blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
    toolchain_manifest_id="blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
)

out_dir = repo / "evidence_store/reports/safety_bundle/blake3"
out_dir.mkdir(parents=True, exist_ok=True)

dry_id = bundle.dry_run_report["artifact_id"].split(":", 1)[1]
sp_id  = bundle.safety_plan["plan_id"].split(":", 1)[1]
apr_id = bundle.approval_request["artifact_id"].split(":", 1)[1]

dry_path = out_dir / f"blake3_{dry_id}.dry_run.json"
sp_path  = out_dir / f"blake3_{sp_id}.safety_plan.json"
apr_path = out_dir / f"blake3_{apr_id}.approval_request.json"

dry_path.write_text(json.dumps(bundle.dry_run_report, indent=2) + "\n", encoding="utf-8")
sp_path.write_text(json.dumps(bundle.safety_plan, indent=2) + "\n", encoding="utf-8")
apr_path.write_text(json.dumps(bundle.approval_request, indent=2) + "\n", encoding="utf-8")

print("WROTE_DRY_RUN:", dry_path)
print("WROTE_SAFETY_PLAN:", sp_path)
print("WROTE_APPROVAL_REQUEST:", apr_path)
PY
WROTE_DRY_RUN: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3_a9f0456ba99883b2163d5d646417a2dbf0d93271441507323e088f2d0dc1999e.dry_run.json
WROTE_SAFETY_PLAN: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3_219a7e0c46dd3c5fd31f19e37e0336511271029257c87630d4cf31b652f14d93.safety_plan.json
WROTE_APPROVAL_REQUEST: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3_1a0397371c036d515cee68d9925920e2b90cde00d379db8c6750d9307caaef45.approval_request.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `38a1f064-4c5d-4fce-ae9e-8bebf8256583`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,220p' evidence_store/reports/safety_bundle/blake3/blake3_a9f0456ba99883b2163d5d646417a2dbf0d93271441507323e088f2d0dc1999e.dry_run.json
{
  "schema_version": "SafetyDryRunReportSchema:1",
  "artifact_type": "DryRunReport",
  "evidence_snapshot_id": "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "toolchain_manifest_id": "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
  "inputs": {
    "plan_ids": [
      "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6"
    ],
    "upstream_object_ids": [
      "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6"
    ]
  },
  "would_happen": [
    {
      "action": "NO_OP",
      "target_ids": [
        "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6"
      ],
      "reversible": true,
      "notes": "NO_VALID_PLAN_ITEMS"
    }
  ],
  "would_not_happen": [
    "NO_FILES_MODIFIED_DRY_RUN_ONLY"
  ],
  "cannot_happen": [],
  "stop_state": "BLOCKED_HUMAN",
  "approval_request_allowed": false,
  "explanation": "Safety dry-run report derived from correction plan (no execution performed).",
  "artifact_id": "blake3:a9f0456ba99883b2163d5d646417a2dbf0d93271441507323e088f2d0dc1999e",
  "created_utc": "2026-02-11T03:17:27Z"
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `df69eec7-6a6c-4754-9948-06572290423a`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --hidden --no-ignore-vcs --fixed-strings -- "blake3:0000000000000000000000000000000000000000000000000000000000000000" \
  src/aletheia_forensis evidence_store || true
evidence_store/plans/correction_plans/blake3/blake3_ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f.json
29:      "target_file_id": "blake3:0000000000000000000000000000000000000000000000000000000000000000"

evidence_store/plans/correction_plans/blake3/blake3_5582c4a8f020d5473474bbb7c0064c16f440589667f1ec5729d828b7e9d41c80.json
1:{"created_timestamp_utc":"2026-02-11T00:17:00Z","dry_run_only":true,"evidence_snapshot_ids":["blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"],"plan_hash":"blake3:5582c4a8f020d5473474bbb7c0064c16f440589667f1ec5729d828b7e9d41c80","plan_id":"blake3:5582c4a8f020d5473474bbb7c0064c16f440589667f1ec5729d828b7e9d41c80","plan_items":[{"action_type":"MARK_REDUNDANT","collision_check":{"collision_detected":false,"details":"NOT_PERFORMED_DRY_RUN_ONLY","performed":false},"item_id":"blake3:b19623ed9e3e64faf470519bb76f46ab2ef2509a56d41cc7dbc71a98d5bc02e2","justification":{"duplicate_object_ids":[],"evidence_ids":["blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"],"mislabel_object_ids":[]},"preconditions":["NO_DUPLICATES_DETECTED"],"reversal_recipe":"REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME","target_file_id":"blake3:0000000000000000000000000000000000000000000000000000000000000000"}],"policy_snapshot_id":"blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa","requires_subsystem5_approval":true,"reversibility_statement":"DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION","schema_version":"CorrectionPlanSchema:1","stop_state":"RESOLVED","toolchain_manifest_id":"blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe"}

evidence_store/plans/correction_plans/blake3/blake3_c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5.json
1:{"created_timestamp_utc":"2026-02-11T00:26:09Z","dry_run_only":true,"evidence_snapshot_ids":["blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"],"plan_hash":"blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5","plan_id":"blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5","plan_items":[{"action_type":"MARK_REDUNDANT","collision_check":{"collision_detected":false,"details":"NOT_PERFORMED_DRY_RUN_ONLY","performed":false},"item_id":"blake3:b19623ed9e3e64faf470519bb76f46ab2ef2509a56d41cc7dbc71a98d5bc02e2","justification":{"duplicate_object_ids":[],"evidence_ids":["blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"],"mislabel_object_ids":[]},"preconditions":["NO_DUPLICATES_DETECTED"],"reversal_recipe":"REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME","target_file_id":"blake3:0000000000000000000000000000000000000000000000000000000000000000"}],"policy_snapshot_id":"blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1","requires_subsystem5_approval":true,"reversibility_statement":"DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION","schema_version":"CorrectionPlanSchema:1","stop_state":"RESOLVED","toolchain_manifest_id":"blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe"}

evidence_store/objects/blake3/blake3:236156508e24f8ecac9f5dc924fb972005c47cd03f98f9aba4c48d99405d26a5.json
1:{"created_utc":"2026-02-11T01:24:13.282491+00:00","platform_fingerprint":{"arch":"x86_64","kernel":"6.11.11-valve26-1-neptune-611-gb3afa9aa9ae7","os":"Linux"},"policy_snapshot_id":"blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1","schema_version":"ToolchainManifestSchema:1","toolchain_manifest_id":"blake3:236156508e24f8ecac9f5dc924fb972005c47cd03f98f9aba4c48d99405d26a5","tools":[{"binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","config_hash":null,"name":"ffprobe","version_string":"unknown"}]}

evidence_store/objects/blake3/blake3:55d2e00be8122cd6969d9e1779c0366a1fd91b0f1a2dc5f484cf48f91002085c.json
1:{"created_utc":"2026-02-01T02:00:11.335176+00:00","platform_fingerprint":{"arch":"x86_64","kernel":"6.11.11-valve26-1-neptune-611-gb3afa9aa9ae7","os":"Linux"},"policy_snapshot_id":"blake3:a14fcbfdaf7e10989277133cbdb1e943ac8ed08a8b7a9c8184c043308cf51e5f","schema_version":"ToolchainManifestSchema:1","toolchain_manifest_id":"blake3:55d2e00be8122cd6969d9e1779c0366a1fd91b0f1a2dc5f484cf48f91002085c","tools":[{"binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","config_hash":null,"name":"ffprobe","version_string":"unknown"}]}

evidence_store/objects/blake3/blake3:6b725e1cd5746d755371e972f627abd99b01ba2e44a3a78f061882c5e7a77d41.json
1:{"comparison_outcome":null,"determinism_envelope":{"advisory_retrieval_set_id":null,"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f","model_hash":null,"policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","schema_version":"QualityObjectSchema:1"},"ec":0.4,"evidence_ids":["blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811"],"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","pq":"UNKNOWN","quality_object_id":"blake3:6b725e1cd5746d755371e972f627abd99b01ba2e44a3a78f061882c5e7a77d41","safety_disposition":"REQUIRES_ESCALATION","schema_version":"QualityObjectSchema:1"}

evidence_store/snapshots/blake3/blake3_61132980b808f3dd1fed305bb4c3d598997f5537d62adcecc74ef9fbd50a3589.json
1:{"created_utc":"2026-02-02T22:57:54Z","evidence_snapshot_id":"blake3:61132980b808f3dd1fed305bb4c3d598997f5537d62adcecc74ef9fbd50a3589","extractors":[{"extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_binary_hash_method":"manifest_v1","extractor_config_hash":"blake3:e1ba5d8eefbed793eb17ff98bbf4307d16d8fa73acda8fb46fee5b1cee27b475","extractor_name":"dev_movies_test_local_fs","schema_version":"ExtractorProvenanceSchema:1"}],"files":[{"byte_size":1359887223,"file_id":"blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"},{"byte_size":1359887223,"file_id":"blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"}],"policy_snapshot_id":"blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d","schema_version":"EvidenceSnapshotSchema:1","stop_state":"RESOLVED"}

evidence_store/objects/blake3/bl/blake3:f3ff40674950baa15b5d1ebb7fd390f0d9a355b0d844b2e4c7371a1484ac25d0.json
1:{"evidence_object_id":"blake3:f3ff40674950baa15b5d1ebb7fd390f0d9a355b0d844b2e4c7371a1484ac25d0","evidence_snapshot_id":"blake3:919f58f8949963193dc0f1936171dbfefea2cf28b7db3205096e959193ef9436","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:e742ef043fdf9603805e44698944ff5c368c66277782ab06be08eee298ca9e0d","file_size":8854687182,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:338de18b317082d537a6165697cba64fc2d7725eda9cf6cd742daef20157fab1","schema_version":"1.0"}

evidence_store/objects/blake3/bl/blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9.json
1:{"evidence_object_id":"blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9","evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59","file_size":2519904003,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1","schema_version":"1.0"}

evidence_store/objects/blake3/bl/blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a.json
1:{"evidence_object_id":"blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a","evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:7edd53f70f1b5a2126496a02669cfc6df3f1822df47b8ee94bfbf13360a240f8","file_size":1064880677,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1","schema_version":"1.0"}

evidence_store/objects/blake3/bl/blake3:665330d5b7b02d54affd4a03c33236707c5aa9be6d8db75671cc1a83c0208994.json
1:{"evidence_object_id":"blake3:665330d5b7b02d54affd4a03c33236707c5aa9be6d8db75671cc1a83c0208994","evidence_snapshot_id":"blake3:919f58f8949963193dc0f1936171dbfefea2cf28b7db3205096e959193ef9436","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:ea811b17f7ca50a9942463517eff5b52926cbf4d597f43e0744737f8ee6f6981","file_size":5170917047,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:338de18b317082d537a6165697cba64fc2d7725eda9cf6cd742daef20157fab1","schema_version":"1.0"}

evidence_store/objects/blake3/bl/blake3:5c43b1bb446c948f46a9116687e3ed228ebaed5a8f1697fd14cb7d3840f1129b.json
1:{"evidence_object_id":"blake3:5c43b1bb446c948f46a9116687e3ed228ebaed5a8f1697fd14cb7d3840f1129b","evidence_snapshot_id":"blake3:cb8bbfdacadfbe91e16fda15ee70b431009b52f05b4d3e0da95e30306c0c00a3","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:4dc72ec5aa1caa33a65636fcc3d5e821f54d54fe8fa462ae77e7a5769aaf98b6","file_hash":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59","file_size":2519904003,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:600c8e6be45d788f449db881db8d46c5fd8bfe23965da71a9eafc60476662feb","schema_version":"1.0"}

evidence_store/objects/blake3/bl/blake3:dbcbec1c716baaa894d2e7f30f80e2fa1e1f39bc74e13b618593da89843aece6.json
1:{"evidence_object_id":"blake3:dbcbec1c716baaa894d2e7f30f80e2fa1e1f39bc74e13b618593da89843aece6","evidence_snapshot_id":"blake3:cb8bbfdacadfbe91e16fda15ee70b431009b52f05b4d3e0da95e30306c0c00a3","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:4dc72ec5aa1caa33a65636fcc3d5e821f54d54fe8fa462ae77e7a5769aaf98b6","file_hash":"blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f","file_size":9147906316,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:600c8e6be45d788f449db881db8d46c5fd8bfe23965da71a9eafc60476662feb","schema_version":"1.0"}

evidence_store/objects/blake3/bl/blake3:1927386a0c423e055cdacd70a09328ea955c31dc7a73fba1e31bf1805790e2e2.json
1:{"evidence_object_id":"blake3:1927386a0c423e055cdacd70a09328ea955c31dc7a73fba1e31bf1805790e2e2","evidence_snapshot_id":"blake3:919f58f8949963193dc0f1936171dbfefea2cf28b7db3205096e959193ef9436","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:04a78e20b8d9ee3e8aee300a07163f3526216f247bd4695aff00cd50eb16b0ec","file_size":4903524418,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:338de18b317082d537a6165697cba64fc2d7725eda9cf6cd742daef20157fab1","schema_version":"1.0"}

evidence_store/objects/blake3/bl/blake3:52f79c3bc2cc261a25948a7130d24fbd49cf217f1a0f8aa9e4ab0c41ed1f160f.json
1:{"evidence_object_id":"blake3:52f79c3bc2cc261a25948a7130d24fbd49cf217f1a0f8aa9e4ab0c41ed1f160f","evidence_snapshot_id":"blake3:566ed231ddd57c356a50b3d367d03cb2a800d470655319df3f206824f2d439cc","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:e1ba5d8eefbed793eb17ff98bbf4307d16d8fa73acda8fb46fee5b1cee27b475","file_hash":"blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f","file_size":9147906316,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d","schema_version":"1.0"}

evidence_store/snapshots/blake3/blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json
1:{"created_utc":"2026-02-03T03:01:09Z","evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractors":[{"extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_binary_hash_method":"manifest_v1","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","extractor_name":"dev_diagnosis_test_local_fs","schema_version":"ExtractorProvenanceSchema:1"}],"files":[{"byte_size":2519904003,"file_id":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59"},{"byte_size":9147906316,"file_id":"blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f"},{"byte_size":1064880677,"file_id":"blake3:7edd53f70f1b5a2126496a02669cfc6df3f1822df47b8ee94bfbf13360a240f8"}],"policy_snapshot_id":"blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1","schema_version":"EvidenceSnapshotSchema:1","stop_state":"RESOLVED"}

evidence_store/snapshots/blake3/blake3_919f58f8949963193dc0f1936171dbfefea2cf28b7db3205096e959193ef9436.json
1:{"created_utc":"2026-02-03T02:56:18Z","evidence_snapshot_id":"blake3:919f58f8949963193dc0f1936171dbfefea2cf28b7db3205096e959193ef9436","extractors":[{"extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_binary_hash_method":"manifest_v1","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","extractor_name":"dev_diagnosis_test_local_fs","schema_version":"ExtractorProvenanceSchema:1"}],"files":[{"byte_size":4903524418,"file_id":"blake3:04a78e20b8d9ee3e8aee300a07163f3526216f247bd4695aff00cd50eb16b0ec"},{"byte_size":8854687182,"file_id":"blake3:e742ef043fdf9603805e44698944ff5c368c66277782ab06be08eee298ca9e0d"},{"byte_size":5170917047,"file_id":"blake3:ea811b17f7ca50a9942463517eff5b52926cbf4d597f43e0744737f8ee6f6981"}],"policy_snapshot_id":"blake3:338de18b317082d537a6165697cba64fc2d7725eda9cf6cd742daef20157fab1","schema_version":"EvidenceSnapshotSchema:1","stop_state":"RESOLVED"}

evidence_store/objects/blake3/bl/blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811.json
1:{"evidence_object_id":"blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811","evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f","file_size":9147906316,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1","schema_version":"1.0"}

evidence_store/objects/blake3/bl/blake3:3a7681dac5b023ab9e293ec8fa77489bfcdc3731de71ec23353a141b65ea49a8.json
1:{"evidence_object_id":"blake3:3a7681dac5b023ab9e293ec8fa77489bfcdc3731de71ec23353a141b65ea49a8","evidence_snapshot_id":"blake3:61132980b808f3dd1fed305bb4c3d598997f5537d62adcecc74ef9fbd50a3589","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:e1ba5d8eefbed793eb17ff98bbf4307d16d8fa73acda8fb46fee5b1cee27b475","file_hash":"blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619","file_size":1359887223,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d","schema_version":"1.0"}

evidence_store/objects/blake3/bl/blake3:8284814db0080a421f7ce7d00964eb1130eed7c8e7e528faee68ceb5b6f422c1.json
1:{"evidence_object_id":"blake3:8284814db0080a421f7ce7d00964eb1130eed7c8e7e528faee68ceb5b6f422c1","evidence_snapshot_id":"blake3:7d7f35587217c007f95d4d4820ef2872ad6fd547e80d9e8b354106e00e9473f2","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:e1ba5d8eefbed793eb17ff98bbf4307d16d8fa73acda8fb46fee5b1cee27b475","file_hash":"blake3:b63a6493c224ec1441c9477d2df6b757429ff941594b68bdee547bfdeafd0f26","file_size":8218345472,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d","schema_version":"1.0"}

evidence_store/objects/blake3/bl/blake3:6da08133c293788d3cdcd54c972d2ecb2080adda987e89a12b5251d26dc2d007.json
1:{"evidence_object_id":"blake3:6da08133c293788d3cdcd54c972d2ecb2080adda987e89a12b5251d26dc2d007","evidence_snapshot_id":"blake3:7d7f35587217c007f95d4d4820ef2872ad6fd547e80d9e8b354106e00e9473f2","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:e1ba5d8eefbed793eb17ff98bbf4307d16d8fa73acda8fb46fee5b1cee27b475","file_hash":"blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619","file_size":1359887223,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d","schema_version":"1.0"}

evidence_store/objects/blake3/bl/blake3:9d36b8ccfe263aff7c5a199711a707503d97a60a5de1cb0078b0807deb562edb.json
1:{"evidence_object_id":"blake3:9d36b8ccfe263aff7c5a199711a707503d97a60a5de1cb0078b0807deb562edb","evidence_snapshot_id":"blake3:e566097dbeebf1cbe834e60990190e3a12db7d16ce4ae40df7e73864e1d2837b","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:e1ba5d8eefbed793eb17ff98bbf4307d16d8fa73acda8fb46fee5b1cee27b475","file_hash":"blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f","file_size":9147906316,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d","schema_version":"1.0"}

evidence_store/objects/blake3/bl/blake3:fdb5a073bc5f03db1b54a53903f76d6bee507ea0a462879a3a88e5474ead616c.json
1:{"evidence_object_id":"blake3:fdb5a073bc5f03db1b54a53903f76d6bee507ea0a462879a3a88e5474ead616c","evidence_snapshot_id":"blake3:566ed231ddd57c356a50b3d367d03cb2a800d470655319df3f206824f2d439cc","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:e1ba5d8eefbed793eb17ff98bbf4307d16d8fa73acda8fb46fee5b1cee27b475","file_hash":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59","file_size":2519904003,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d","schema_version":"1.0"}

evidence_store/objects/blake3/bl/blake3:3c7aadc0659bdc0b14a79c54666a5043e0c28174084a099ac427dce7127bb8a6.json
1:{"evidence_object_id":"blake3:3c7aadc0659bdc0b14a79c54666a5043e0c28174084a099ac427dce7127bb8a6","evidence_snapshot_id":"blake3:cb8bbfdacadfbe91e16fda15ee70b431009b52f05b4d3e0da95e30306c0c00a3","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:4dc72ec5aa1caa33a65636fcc3d5e821f54d54fe8fa462ae77e7a5769aaf98b6","file_hash":"blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619","file_size":1359887223,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:600c8e6be45d788f449db881db8d46c5fd8bfe23965da71a9eafc60476662feb","schema_version":"1.0"}

evidence_store/snapshots/blake3/blake3_cb8bbfdacadfbe91e16fda15ee70b431009b52f05b4d3e0da95e30306c0c00a3.json
1:{"created_utc":"2026-02-03T01:44:43Z","evidence_snapshot_id":"blake3:cb8bbfdacadfbe91e16fda15ee70b431009b52f05b4d3e0da95e30306c0c00a3","extractors":[{"extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_binary_hash_method":"manifest_v1","extractor_config_hash":"blake3:4dc72ec5aa1caa33a65636fcc3d5e821f54d54fe8fa462ae77e7a5769aaf98b6","extractor_name":"dev_movies_test_local_fs","schema_version":"ExtractorProvenanceSchema:1"}],"files":[{"byte_size":2519904003,"file_id":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59"},{"byte_size":1359887223,"file_id":"blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"},{"byte_size":1359887223,"file_id":"blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"},{"byte_size":9147906316,"file_id":"blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f"}],"policy_snapshot_id":"blake3:600c8e6be45d788f449db881db8d46c5fd8bfe23965da71a9eafc60476662feb","schema_version":"EvidenceSnapshotSchema:1","stop_state":"RESOLVED"}

evidence_store/objects/blake3/bl/blake3:b973ccd1f483b14a43da0abd4657cfd42988bbab714dcab150b87f0aec30b689.json
1:{"evidence_object_id":"blake3:b973ccd1f483b14a43da0abd4657cfd42988bbab714dcab150b87f0aec30b689","evidence_snapshot_id":"blake3:e566097dbeebf1cbe834e60990190e3a12db7d16ce4ae40df7e73864e1d2837b","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:e1ba5d8eefbed793eb17ff98bbf4307d16d8fa73acda8fb46fee5b1cee27b475","file_hash":"blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619","file_size":1359887223,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d","schema_version":"1.0"}

evidence_store/objects/blake3/bl/blake3:b0e853f2d7c888fcaae8c4f4b8f21665420725e13ef95285e1d43b5adbaec719.json
1:{"evidence_object_id":"blake3:b0e853f2d7c888fcaae8c4f4b8f21665420725e13ef95285e1d43b5adbaec719","evidence_snapshot_id":"blake3:e566097dbeebf1cbe834e60990190e3a12db7d16ce4ae40df7e73864e1d2837b","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:e1ba5d8eefbed793eb17ff98bbf4307d16d8fa73acda8fb46fee5b1cee27b475","file_hash":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59","file_size":2519904003,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d","schema_version":"1.0"}

evidence_store/snapshots/blake3/blake3_e566097dbeebf1cbe834e60990190e3a12db7d16ce4ae40df7e73864e1d2837b.json
1:{"created_utc":"2026-02-03T00:23:15Z","evidence_snapshot_id":"blake3:e566097dbeebf1cbe834e60990190e3a12db7d16ce4ae40df7e73864e1d2837b","extractors":[{"extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_binary_hash_method":"manifest_v1","extractor_config_hash":"blake3:e1ba5d8eefbed793eb17ff98bbf4307d16d8fa73acda8fb46fee5b1cee27b475","extractor_name":"dev_movies_test_local_fs","schema_version":"ExtractorProvenanceSchema:1"}],"files":[{"byte_size":2519904003,"file_id":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59"},{"byte_size":1359887223,"file_id":"blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"},{"byte_size":1359887223,"file_id":"blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"},{"byte_size":9147906316,"file_id":"blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f"}],"policy_snapshot_id":"blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d","schema_version":"EvidenceSnapshotSchema:1","stop_state":"RESOLVED"}

evidence_store/objects/blake3/blake3:22d4c9bdda37528be47067fbc202dc269c616ef6044ed0288fa289ea7f960762.json
1:{"comparison_outcome":null,"determinism_envelope":{"advisory_retrieval_set_id":null,"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:7edd53f70f1b5a2126496a02669cfc6df3f1822df47b8ee94bfbf13360a240f8","model_hash":null,"policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","schema_version":"QualityObjectSchema:1"},"ec":0.4,"evidence_ids":["blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a"],"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","pq":"UNKNOWN","quality_object_id":"blake3:22d4c9bdda37528be47067fbc202dc269c616ef6044ed0288fa289ea7f960762","safety_disposition":"REQUIRES_ESCALATION","schema_version":"QualityObjectSchema:1"}

evidence_store/objects/blake3/blake3:0db5536029bdf7976f4a1a9ca998d5f9c06b80b36f6c221f4640e886ede39385.json
1:{"comparison_outcome":null,"determinism_envelope":{"advisory_retrieval_set_id":null,"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59","model_hash":null,"policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","schema_version":"QualityObjectSchema:1"},"ec":0.4,"ec_penalties_applied":[{"code":"missing_primary_video_stream","weight":"0.40"},{"code":"missing_primary_audio_stream","weight":"0.20"}],"ec_reasons":["penalty_applied:missing_primary_video_stream","penalty_applied:missing_primary_audio_stream"],"evidence_ids":["blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9"],"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","pq":"UNKNOWN","quality_object_id":"blake3:0db5536029bdf7976f4a1a9ca998d5f9c06b80b36f6c221f4640e886ede39385","safety_disposition":"REQUIRES_ESCALATION","schema_version":"QualityObjectSchema:1"}

evidence_store/objects/blake3/blake3:bfb673fcf8f7ebc131413590773de70c0ca96803bfd54e276211e7b91208dd12.json
1:{"comparison_outcome":null,"determinism_envelope":{"advisory_retrieval_set_id":null,"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f","model_hash":null,"policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","schema_version":"QualityObjectSchema:1"},"ec":0.4,"ec_penalties_applied":[{"code":"missing_primary_video_stream","weight":"0.40"},{"code":"missing_primary_audio_stream","weight":"0.20"}],"ec_reasons":["penalty_applied:missing_primary_video_stream","penalty_applied:missing_primary_audio_stream"],"evidence_ids":["blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811"],"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","pq":"UNKNOWN","quality_object_id":"blake3:bfb673fcf8f7ebc131413590773de70c0ca96803bfd54e276211e7b91208dd12","safety_disposition":"REQUIRES_ESCALATION","schema_version":"QualityObjectSchema:1"}

evidence_store/snapshots/blake3/blake3_7d7f35587217c007f95d4d4820ef2872ad6fd547e80d9e8b354106e00e9473f2.json
1:{"created_utc":"2026-02-03T00:01:32Z","evidence_snapshot_id":"blake3:7d7f35587217c007f95d4d4820ef2872ad6fd547e80d9e8b354106e00e9473f2","extractors":[{"extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_binary_hash_method":"manifest_v1","extractor_config_hash":"blake3:e1ba5d8eefbed793eb17ff98bbf4307d16d8fa73acda8fb46fee5b1cee27b475","extractor_name":"dev_movies_test_local_fs","schema_version":"ExtractorProvenanceSchema:1"}],"files":[{"byte_size":1359887223,"file_id":"blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"},{"byte_size":1359887223,"file_id":"blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"},{"byte_size":8218345472,"file_id":"blake3:b63a6493c224ec1441c9477d2df6b757429ff941594b68bdee547bfdeafd0f26"}],"policy_snapshot_id":"blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d","schema_version":"EvidenceSnapshotSchema:1","stop_state":"RESOLVED"}

evidence_store/objects/blake3/blake3:19cd3f120d200f1c94e2c70213075efa60788f2be863669c068384b288028a37.json
1:{"comparison_outcome":null,"determinism_envelope":{"advisory_retrieval_set_id":null,"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59","model_hash":null,"policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","schema_version":"QualityObjectSchema:1"},"ec":0.4,"evidence_ids":["blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9"],"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","pq":"UNKNOWN","quality_object_id":"blake3:19cd3f120d200f1c94e2c70213075efa60788f2be863669c068384b288028a37","safety_disposition":"REQUIRES_ESCALATION","schema_version":"QualityObjectSchema:1"}

evidence_store/objects/blake3/blake3:41a59bbdf43cd77f8a21fab1708f9852fd0811bf0f390a242eea119a774fa549.json
1:{"comparison_outcome":null,"determinism_envelope":{"advisory_retrieval_set_id":null,"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59","model_hash":null,"policy_snapshot_id":"blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34","schema_version":"QualityObjectSchema:1"},"ec":1.0,"evidence_ids":["blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9"],"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","policy_snapshot_id":"blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34","pq":"UNKNOWN","quality_object_id":"blake3:41a59bbdf43cd77f8a21fab1708f9852fd0811bf0f390a242eea119a774fa549","safety_disposition":"REQUIRES_ESCALATION","schema_version":"QualityObjectSchema:1"}

evidence_store/objects/blake3/blake3:0667b774a90b8f30b2cd6133e2609290563ba4f82f865a8ee6d826ea261b23fa.json
1:{"comparison_outcome":null,"determinism_envelope":{"advisory_retrieval_set_id":null,"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f","model_hash":null,"policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","schema_version":"QualityObjectSchema:1"},"ec":0.39999999999999997,"evidence_ids":["blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811"],"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","pq":"UNKNOWN","quality_object_id":"blake3:0667b774a90b8f30b2cd6133e2609290563ba4f82f865a8ee6d826ea261b23fa","safety_disposition":"REQUIRES_ESCALATION","schema_version":"QualityObjectSchema:1"}

evidence_store/snapshots/blake3/blake3_566ed231ddd57c356a50b3d367d03cb2a800d470655319df3f206824f2d439cc.json
1:{"created_utc":"2026-02-03T02:02:27Z","evidence_snapshot_id":"blake3:566ed231ddd57c356a50b3d367d03cb2a800d470655319df3f206824f2d439cc","extractors":[{"extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_binary_hash_method":"manifest_v1","extractor_config_hash":"blake3:e1ba5d8eefbed793eb17ff98bbf4307d16d8fa73acda8fb46fee5b1cee27b475","extractor_name":"dev_movies_test_local_fs","schema_version":"ExtractorProvenanceSchema:1"}],"files":[{"byte_size":2519904003,"file_id":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59"},{"byte_size":9147906316,"file_id":"blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f"}],"policy_snapshot_id":"blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d","schema_version":"EvidenceSnapshotSchema:1","stop_state":"RESOLVED"}

evidence_store/objects/blake3/blake3:c045efcd7972b0362671d0dd3a59becefdd3a0b9e9278511b56141ad144cfe1f.json
1:{"comparison_outcome":null,"determinism_envelope":{"advisory_retrieval_set_id":null,"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:7edd53f70f1b5a2126496a02669cfc6df3f1822df47b8ee94bfbf13360a240f8","model_hash":null,"policy_snapshot_id":"blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34","schema_version":"QualityObjectSchema:1"},"ec":1.0,"evidence_ids":["blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a"],"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","policy_snapshot_id":"blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34","pq":"UNKNOWN","quality_object_id":"blake3:c045efcd7972b0362671d0dd3a59becefdd3a0b9e9278511b56141ad144cfe1f","safety_disposition":"REQUIRES_ESCALATION","schema_version":"QualityObjectSchema:1"}

evidence_store/objects/blake3/blake3:4ff510827f2d2aef73b615798a44f2c24c871b9fe51e4130852047b52d244af7.json
1:{"comparison_outcome":null,"determinism_envelope":{"advisory_retrieval_set_id":null,"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:7edd53f70f1b5a2126496a02669cfc6df3f1822df47b8ee94bfbf13360a240f8","model_hash":null,"policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","schema_version":"QualityObjectSchema:1"},"ec":0.4,"ec_penalties_applied":[{"code":"missing_primary_video_stream","weight":"0.40"},{"code":"missing_primary_audio_stream","weight":"0.20"}],"ec_reasons":["penalty_applied:missing_primary_video_stream","penalty_applied:missing_primary_audio_stream"],"evidence_ids":["blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a"],"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","pq":"UNKNOWN","quality_object_id":"blake3:4ff510827f2d2aef73b615798a44f2c24c871b9fe51e4130852047b52d244af7","safety_disposition":"REQUIRES_ESCALATION","schema_version":"QualityObjectSchema:1"}

evidence_store/objects/blake3/blake3:ccc99d78cf4553334bbef6f1a3337a1cff83938c0d0a5bee8436596a9b2873c8.json
1:{"comparison_outcome":null,"determinism_envelope":{"advisory_retrieval_set_id":null,"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59","model_hash":null,"policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","schema_version":"QualityObjectSchema:1"},"ec":0.39999999999999997,"evidence_ids":["blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9"],"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","pq":"UNKNOWN","quality_object_id":"blake3:ccc99d78cf4553334bbef6f1a3337a1cff83938c0d0a5bee8436596a9b2873c8","safety_disposition":"REQUIRES_ESCALATION","schema_version":"QualityObjectSchema:1"}

evidence_store/objects/blake3/blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json
1:{"comparison_outcome":null,"determinism_envelope":{"advisory_retrieval_set_id":null,"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f","model_hash":null,"policy_snapshot_id":"blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34","schema_version":"QualityObjectSchema:1"},"ec":1.0,"evidence_ids":["blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811"],"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","policy_snapshot_id":"blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34","pq":"UNKNOWN","quality_object_id":"blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b","safety_disposition":"REQUIRES_ESCALATION","schema_version":"QualityObjectSchema:1"}

evidence_store/objects/blake3/blake3:532fb8a6f289d18ebceea6b199dc0082bf91d6fad0603b07ba0f58ee22e0e83a.json
1:{"comparison_outcome":null,"determinism_envelope":{"advisory_retrieval_set_id":null,"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:7edd53f70f1b5a2126496a02669cfc6df3f1822df47b8ee94bfbf13360a240f8","model_hash":null,"policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","schema_version":"QualityObjectSchema:1"},"ec":0.39999999999999997,"evidence_ids":["blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a"],"evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","policy_snapshot_id":"blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9","pq":"UNKNOWN","quality_object_id":"blake3:532fb8a6f289d18ebceea6b199dc0082bf91d6fad0603b07ba0f58ee22e0e83a","safety_disposition":"REQUIRES_ESCALATION","schema_version":"QualityObjectSchema:1"}

evidence_store/reports/correction_dry_run/blake3/blake3_66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94.json
27:        "blake3:0000000000000000000000000000000000000000000000000000000000000000"

evidence_store/reports/correction_dry_run/blake3/blake3_e9e1eb8e96b6089b1f924a121bfc6d6f2e1013b01273f4a7e8c0248e1d63e271.json
27:        "blake3:0000000000000000000000000000000000000000000000000000000000000000"

evidence_store/reports/safety_bundle/blake3/blake3_66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94.dry_run.json
27:        "blake3:0000000000000000000000000000000000000000000000000000000000000000"
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `aeb3d52f-996c-404c-953e-cfdcd3d9c26b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
set -euo pipefail && \
for f in \
  evidence_store/plans/correction_plans/blake3/*.json \
  evidence_store/reports/correction_dry_run/blake3/*.json \
  evidence_store/reports/safety_bundle/blake3/*.json \
; do
  [ -f "$f" ] || continue
  if rg -q --fixed-strings -- "blake3:0000000000000000000000000000000000000000000000000000000000000000" "$f"; then
    echo "DELETE_STALE_ARTIFACT: $f"
    rm -f -- "$f"
  fi
done
DELETE_STALE_ARTIFACT: evidence_store/plans/correction_plans/blake3/blake3_5582c4a8f020d5473474bbb7c0064c16f440589667f1ec5729d828b7e9d41c80.json
DELETE_STALE_ARTIFACT: evidence_store/plans/correction_plans/blake3/blake3_ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f.json
DELETE_STALE_ARTIFACT: evidence_store/plans/correction_plans/blake3/blake3_c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5.json
DELETE_STALE_ARTIFACT: evidence_store/reports/correction_dry_run/blake3/blake3_66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94.json
DELETE_STALE_ARTIFACT: evidence_store/reports/correction_dry_run/blake3/blake3_e9e1eb8e96b6089b1f924a121bfc6d6f2e1013b01273f4a7e8c0248e1d63e271.json
DELETE_STALE_ARTIFACT: evidence_store/reports/safety_bundle/blake3/blake3_66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94.dry_run.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `672fbd89-4f03-45be-a309-74fd3fe9a475`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import io, json
from contextlib import redirect_stdout
from pathlib import Path

from aletheia_forensis.runners import dupe_mislabel_snapshot

repo = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

argv = [
    "--repo-root", str(repo),
    "--policy-snapshot-id", "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
    "--evidence-snapshot-id", "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
    "--toolchain-manifest-id", "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
]

buf = io.StringIO()
with redirect_stdout(buf):
    rc = dupe_mislabel_snapshot.main(argv)

out = buf.getvalue().strip()
if rc != 0:
    raise SystemExit(f"runner returned non-zero: {rc}")
if not out:
    raise SystemExit("runner produced no output")

plan = json.loads(out)

pid = plan["plan_id"]
dst = repo / "evidence_store/plans/correction_plans/blake3" / ("blake3_" + pid.split(":",1)[1] + ".json")
dst.write_text(json.dumps(plan, indent=2) + "\n", encoding="utf-8")

print("RUNNER_RC:", rc)
print("PLAN_ID:", pid)
print("WROTE_PLAN:", dst)
print("PLAN_ITEMS_LEN:", len(plan.get("plan_items", [])))
PY
RUNNER_RC: 0
PLAN_ID: blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6
WROTE_PLAN: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/blake3_e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6.json
PLAN_ITEMS_LEN: 0
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

repo = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
plans_dir = repo / "evidence_store/plans/correction_plans/blake3"

# newest plan by mtime
plan_path = sorted(plans_dir.glob("blake3_*.json"), key=lambda p: p.stat().st_mtime, reverse=True)[0]
plan = json.loads(plan_path.read_text(encoding="utf-8"))

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
    policy_snapshot_id="blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
    toolchain_manifest_id="blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
)

out_dir = repo / "evidence_store/reports/safety_bundle/blake3"
out_dir.mkdir(parents=True, exist_ok=True)

dry_id = bundle.dry_run_report["artifact_id"].split(":", 1)[1]
sp_id  = bundle.safety_plan["plan_id"].split(":", 1)[1]
apr_id = bundle.approval_request["artifact_id"].split(":", 1)[1]

dry_path = out_dir / f"blake3_{dry_id}.dry_run.json"
sp_path  = out_dir / f"blake3_{sp_id}.safety_plan.json"
apr_path = out_dir / f"blake3_{apr_id}.approval_request.json"

dry_path.write_text(json.dumps(bundle.dry_run_report, indent=2) + "\n", encoding="utf-8")
sp_path.write_text(json.dumps(bundle.safety_plan, indent=2) + "\n", encoding="utf-8")
apr_path.write_text(json.dumps(bundle.approval_request, indent=2) + "\n", encoding="utf-8")

print("INPUT_PLAN_PATH:", plan_path)
print("WROTE_DRY_RUN:", dry_path)
print("WROTE_SAFETY_PLAN:", sp_path)
print("WROTE_APPROVAL_REQUEST:", apr_path)
PY
INPUT_PLAN_PATH: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/blake3_e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6.json
WROTE_DRY_RUN: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3_a9f0456ba99883b2163d5d646417a2dbf0d93271441507323e088f2d0dc1999e.dry_run.json
WROTE_SAFETY_PLAN: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3_219a7e0c46dd3c5fd31f19e37e0336511271029257c87630d4cf31b652f14d93.safety_plan.json
WROTE_APPROVAL_REQUEST: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3_bfd55f5eb9c70464cc671bb4bec975df9cde7676ac1d66fd7b7161ed98f036ab.approval_request.json
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --hidden --no-ignore-vcs --fixed-strings -- \
"blake3:0000000000000000000000000000000000000000000000000000000000000000" \
evidence_store/plans/correction_plans/blake3 \
evidence_store/reports/correction_dry_run/blake3 \
evidence_store/reports/safety_bundle/blake3 || true
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `919d40e0-b2af-4641-a14c-116f1832373e`

(1)(deck@steamdeck ~)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis/
(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.run_library ...
(deck@steamdeck aletheia-forensis)$ 

the first one crashed Konsole, this is the second

---

## Source user message `1d8fb69d-52ad-4658-b160-c6e55422fc65`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from pathlib import Path
import aletheia_forensis

pkg_dir = Path(aletheia_forensis.__file__).resolve().parent
main_py = pkg_dir / "__main__.py"
print("PACKAGE_DIR:", pkg_dir)
print("__main__.py exists:", main_py.exists())
if main_py.exists():
    txt = main_py.read_text(encoding="utf-8")
    print("__main__.py first 40 lines:")
    print("\n".join(txt.splitlines()[:40]))
PY
PACKAGE_DIR: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis
__main__.py exists: False
(deck@steamdeck aletheia-forensis)$ 

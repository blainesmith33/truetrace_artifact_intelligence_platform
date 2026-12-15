# Actual live DoctorReport and EvidenceObject terminal origin

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9j. AI Operator _ Library Doctor_698bd846-c1cc-8333-9f84-7c12e700cb8b.raw.json` (blob `51c0399149a8112092982a8da11d6c442b763b11`); Markdown blob `572b94a8d83186734ef3b35c4be6826b66d1d86b`. Historical evidence only, not new authorization or runtime certification.

## Source user message `8b62113c-d2c0-4837-bee4-5a70f0e228e3`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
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

## Source user message `55c8d6ca-2640-4f07-b49d-73ccf2efff19`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
set -euo pipefail

echo "=== doctor report ==="
cat evidence_store/operator_reports/dr_15822978ce3a4685359c62bd04600c4e0a239ff19855d354fe92408501b24a0c.json

echo
echo "=== confirm episodic candidate EvidenceObject exists in store ==="
ls -1 evidence_store/objects/blake3 | rg -n "3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a" || true

echo
echo "=== confirm snapshot exists ==="
ls -1 evidence_store/snapshots/blake3 | rg -n "3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" || true
=== doctor report ===
{"determinism":{"advisory_retrieval_set_id":null,"input_artifact_ids":["blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811","blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a","blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9","blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"],"model_hash":null},"doctor_report_id":"dr_15822978ce3a4685359c62bd04600c4e0a239ff19855d354fe92408501b24a0c","evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","findings":[{"authoritative_refs":["blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811","blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9"],"explanation":"Multiple distinct EvidenceObjects fall into the same ffprobe-derived runtime bucket.\nruntime_bucket_seconds: 6350 (bucket_size=10)\npaths:\n - /run/media/deck/20 TB/diagnosis_test/Adjustment Bureau, The (2011)/Adjustment Bureau, The (2011).mkv\n - /run/media/deck/20 TB/diagnosis_test/Adjustment_Bureau_The_2011_PG-13/Adjustment_Bureau_The_2011_PG-13.mkv","finding_code":"POSSIBLE_SAME_RUNTIME","recommended_action":"RUN_IDENTITY_AND_QUALITY_PIPELINE","severity":"WARNING","stop_state":"UNKNOWN_PENDING"},{"authoritative_refs":["blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a"],"explanation":"One or more files appear to be episodic/TV-like based on ffprobe-derived metadata (tags/chapters) and/or multi-file duration clustering (>=3 similar files) and/or a weak episode-duration window. This is diagnostic only and does not assert identity.\nevidence_object_id | reason | path:\n - blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a | duration_weak_window:2656.318s | /run/media/deck/20 TB/diagnosis_test/BONES_S1_D1_B_Title1(main).mkv","finding_code":"POSSIBLE_EPISODIC_CONTENT","recommended_action":"RUN_IDENTITY_AND_QUALITY_PIPELINE","severity":"WARNING","stop_state":"UNKNOWN"}],"inputs":[{"artifact_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","authoritative":true,"schema_key":"evidence_snapshot"},{"artifact_id":"blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1","authoritative":true,"schema_key":"policy_snapshot"},{"artifact_id":"blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811","authoritative":true,"schema_key":"evidence_object"},{"artifact_id":"blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a","authoritative":true,"schema_key":"evidence_object"},{"artifact_id":"blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9","authoritative":true,"schema_key":"evidence_object"}],"operator_scope":{"allowed_issue_types":["DUPLICATE","QUALITY_DIVERGENCE"],"identity_scope_ids":["identity_scope_dev_diagnosis_test"],"schema_id":"https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json","schema_version":"1.0"},"policy_snapshot_id":"blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1","schema_id":"https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json","schema_version":"1.0","toolchain_manifest_id":"toolchain_dev_diagnosis_test_v1"}

=== confirm episodic candidate EvidenceObject exists in store ===

=== confirm snapshot exists ===
1:blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `96037d04-5e86-4f20-bfd6-54f0d57d95e0`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
set -euo pipefail

echo "=== locate EvidenceObjects referenced by doctor report ==="
for id in \
  blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811 \
  blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a \
  blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9
do
  echo
  echo "--- $id ---"
  find evidence_store/objects/blake3 -type f -name '*.json' -print \
    | rg -n "$(printf '%s' "$id" | sed 's/:/_/g')\.json$" || true
done
=== locate EvidenceObjects referenced by doctor report ===

--- blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811 ---

--- blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a ---

--- blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9 ---
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `0ba38381-a58d-4eaa-a469-92ea94d1a0a6`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
set -euo pipefail

echo "=== search EvidenceObject storage by CONTENT (evidence_object_id) ==="
for id in \
  blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811 \
  blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a \
  blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9
do
  echo
  echo "--- $id ---"
  rg -n --hidden --no-ignore-vcs -S "\"evidence_object_id\"\\s*:\\s*\"$id\"" evidence_store/objects || true
done

echo
echo "=== show shallow layout of evidence_store/objects ==="
find evidence_store/objects -maxdepth 3 -type d -print | sort
=== search EvidenceObject storage by CONTENT (evidence_object_id) ===

--- blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811 ---
evidence_store/objects/blake3/bl/blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811.json
1:{"evidence_object_id":"blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811","evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f","file_size":9147906316,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1","schema_version":"1.0"}

--- blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a ---
evidence_store/objects/blake3/bl/blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a.json
1:{"evidence_object_id":"blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a","evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:7edd53f70f1b5a2126496a02669cfc6df3f1822df47b8ee94bfbf13360a240f8","file_size":1064880677,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1","schema_version":"1.0"}

--- blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9 ---
evidence_store/objects/blake3/bl/blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9.json
1:{"evidence_object_id":"blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9","evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59","file_size":2519904003,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1","schema_version":"1.0"}

=== show shallow layout of evidence_store/objects ===
evidence_store/objects
evidence_store/objects/blake3
evidence_store/objects/blake3/bl
(deck@steamdeck aletheia-forensis)$ 

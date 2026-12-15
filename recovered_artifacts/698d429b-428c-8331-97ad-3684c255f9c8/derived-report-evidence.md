# Derived report evidence and harness assertion correction

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9o. AI Operator _ Library Doctor_698d429b-428c-8331-97ad-3684c255f9c8.raw.json` (blob `57072655871bcbebf13d7c5b1a1c3b3f31959447`); Markdown blob `35570f575783053e99f9f6fbc07c1ef1071c9705`. Historical evidence only, not new authorization or runtime certification.

## Source user message `c1572472-71c6-4e7a-a1ba-673acabe87cd`

(deck@steamdeck aletheia-forensis)$ python3 - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

report_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json")
out_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/work/duplicate_filehash_groups.txt")

report = json.loads(report_path.read_text(encoding="utf-8"))

dupes = [f for f in report.get("findings", []) if f.get("finding_code") == "DUPLICATE_CONTENT"]

def extract_file_hash_and_paths(expl: str) -> tuple[str | None, list[str]]:
    # explanation format in dev_diagnosis_test:
    # "Same file_hash detected at multiple paths.\nfile_hash: <hash>\npaths:\n - <p1>\n - <p2>..."
    h = None
    paths: list[str] = []
    for line in expl.splitlines():
        line = line.rstrip("\n")
        if line.startswith("file_hash:"):
            h = line.split("file_hash:", 1)[1].strip()
        elif line.startswith(" - "):
            paths.append(line[3:])
    return h, paths

lines: list[str] = []
for f in dupes:
    expl = f.get("explanation", "")
    if not isinstance(expl, str):
        continue
    h, paths = extract_file_hash_and_paths(expl)
    if not h or len(paths) < 2:
        continue
    lines.append(f"{h} :: {len(paths)} paths")
    for p in sorted(paths):
        lines.append(f"  - {p}")
    lines.append("")

out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text("\n".join(lines), encoding="utf-8")

print("WROTE:", out_path)
print("DUP_GROUPS:", len(dupes))
PY
WROTE: /home/deck/ai-computer-diagnostician/aletheia-forensis/work/duplicate_filehash_groups.txt
DUP_GROUPS: 523
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `bb384358-b1ee-4159-9f9d-433f2d94f31d`

PYint("CONSERVATIVE_RECLAIMABLE_GiB:", f"{gib(total_waste):.2f}")a}")al {gib(total):.2f} GiB)")ot MISSING.
WROTE: /home/deck/ai-computer-diagnostician/aletheia-forensis/work/duplicate_filehash_groups_reclaimable_sorted.txt
GROUPS: 523
CONSERVATIVE_RECLAIMABLE_GiB: 2255.82
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `b79af870-b33b-4766-b4a3-27baa0979ae7`

    if not expected:
        expected.append("NO_ISSUES_DETECTED")

    codes = sorted(set(f["finding_code"] for f in loaded["findings"]))

    summary = {
        "finding_categories": codes,
        "duplicate_groups": sum(1 for f in loaded["findings"] if f["finding_code"] == "DUPLICATE_CONTENT"),
        "runtime_groups": sum(1 for f in loaded["findings"] if f["finding_code"] == "POSSIBLE_SAME_RUNTIME"),
        "episodic_flags": sum(1 for f in loaded["findings"] if f["finding_code"] == "POSSIBLE_EPISODIC_CONTENT"),
    }

    print("DEV_DIAGNOSIS_TEST_COMPLETE")
    print("finding_categories:", ",".join(codes))
    print("duplicate_groups:", summary["duplicate_groups"])
    print("runtime_groups:", summary["runtime_groups"])
    print("episodic_flags:", summary["episodic_flags"])

if __name__ == "__main__":
    main()

---

## Source user message `3db52284-5add-4199-9dd8-372d0a968b97`

you do realize this is another almost 24 hour scan correct?

---

## Source user message `040a254c-ac29-429a-934f-3f472bc9fd92`

(deck@steamdeck aletheia-forensis)$ python3 - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from collections import Counter

# Existing doctor report (no re-scan)
report_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json")

out_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/work/dev_diagnosis_summary.json")

report = json.loads(report_path.read_text(encoding="utf-8"))

findings = report.get("findings", [])

codes = [f.get("finding_code") for f in findings if isinstance(f.get("finding_code"), str)]
counter = Counter(codes)

summary = {
    "schema": "dev_diagnosis_summary_v1",
    "doctor_report_id": report.get("doctor_report_id"),
    "evidence_snapshot_id": report.get("evidence_snapshot_id"),
    "policy_snapshot_id": report.get("policy_snapshot_id"),
    "total_findings": len(findings),
    "finding_categories": sorted(set(codes)),
    "counts_by_category": dict(sorted(counter.items())),
}

out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

print("WROTE:", out_path)
print("TOTAL_FINDINGS:", summary["total_findings"])
print("COUNTS_BY_CATEGORY:", summary["counts_by_category"])
PY
WROTE: /home/deck/ai-computer-diagnostician/aletheia-forensis/work/dev_diagnosis_summary.json
TOTAL_FINDINGS: 1116
COUNTS_BY_CATEGORY: {'DUPLICATE_CONTENT': 523, 'POSSIBLE_EPISODIC_CONTENT': 1, 'POSSIBLE_SAME_RUNTIME': 592}
(deck@steamdeck aletheia-forensis)$ 

so clearly this is in NO WAY accurate. this says "possible episodic content": 1 half of the size of this library is tv shows. so this is NOT correct.

---

## Source user message `ca9cb977-57ce-41e0-a558-e1de74279c15`

EPISODIC_FINDINGS: 1
EPISODIC_REF_COUNT: 4809
 - blake3:000118996d1272d4e31f3cc8f2272ba1ab260af5a45db9d7137c3b31d94eaed7
 - blake3:0001c29e3f8ea71c95ab31e8af8a72817e8ee8272044cd5cebaf6d0a9d94a233
 - blake3:000cb4f9b709ff1f8bcf594b015b5d0b6cce7d520449a93341b2d78ea7339a83
 - blake3:00157417bdde7def4385e833df1b87b4944f1ba36444e2f865c9d450027f3b2d
 - blake3:0018a2079a7c76c5bedf60c4801feab00c33e0db0fec10955f83cb4018ea46e0
 - blake3:0025dec5efc7b3f78d95cd59fe591fb5c3e34345c2c8bfd1e4a8f5c4729177d7
 - blake3:002a28840a8f7c2b39b61137074d256ad8d7b9d2036b549b0a7c223218cbb07b
 - blake3:003484d1c29ab569d2056da80504f8389430989874c37e4d12038a4e9832f831
 - blake3:004560feab17ed6ad7825900c2240f0dee34045af6d64f275c28e011d924fd26
 - blake3:0048e46eaddb03491257e201756611e650d4eb8b95254a72ba86e28600783936
 - blake3:006757b7d4a852cecde336cb058387de9a2bf6070d055471a4fc4d8462e8e084
 - blake3:006d3024f4f4bf38c283f2079960a150fa88dcc1c81613fdbac1d7cc4b8e5e4b
 - blake3:0075441bc9dcfd8f73063fda282bf564967b8fe935e107f853ea42863954fbb2
 - blake3:00772b29a929694bd5a7a750ff4dce0487b5bacfec6e2db6d444301381a02aa7
 - blake3:007778f0f59f8a1000ae75e2e9d40ea49cdd394963ece68e685e391f1c51e293
 - blake3:0088e3caa4aa4954cdfaee571c476f44c5cfc8f83d8bfca879452d29ca29dab6
 - blake3:009094049f60a012aebc218ae3f6ce87959cce31ff6205d0ed9d724f725e1ab7
 - blake3:00aad32d950e3cabbf4a60a0e6949972d39c8d64e4fcd1b722a41173e8a88054
 - blake3:00acd77f045984f790e90ec6a896b466fd1ea734b0a69cf5d5accc657a12caa7
 - blake3:00c13c1b809a172999a4dfa831942e6ebc950e8838213e50e0ad77a5cc8e4554
 - blake3:00c2354d6f3c8da00105e161f97d0b9dbe64deb3350822ec468e7ab435d2546a
 - blake3:00c60a1bc0ad62866fd4f198a9f75c69c672b335cf3ff4d8c727e7031793f7ee
 - blake3:00c9949f5988a6dd04bb8b041028f5059dd8249fa91bd510b591b1088a06bede
 - blake3:00eabf00272c3e72793de455e01ac932dbfbb00333dfaf037edfc23a0b4e4afc
 - blake3:00ebf7ad4813a67f44c3325d76ab710d71ee2e5e3ea70a8d0ea285e5649f1178
EXPLANATION_LINES: 4811
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `5cff5484-4e8f-408f-85b8-4eff8a88c43f`

WROTE: /home/deck/ai-computer-diagnostician/aletheia-forensis/work/episodic_candidates_paths.txt
EPISODIC_PATHS: 4809
(deck@steamdeck aletheia-forensis)$ 

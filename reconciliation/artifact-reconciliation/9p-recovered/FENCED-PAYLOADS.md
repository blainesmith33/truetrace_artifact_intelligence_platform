# Historical matched fences (not current instructions)

## Block 0, line 427

```
.
```

## Block 1, line 447

```
.
```

## Block 2, line 467

```
.
```

## Block 3, line 493

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
set -euo pipefail && \
DR="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
test -f "$DR" && \
jq -e '
  .doctor_report_id,
  .evidence_snapshot_id,
  .stop_state,
  .status
' "$DR" >/dev/null && \
echo "DoctorReport file OK: $DR" && \
echo -n "doctor_report_id: " && jq -r '.doctor_report_id' "$DR" && \
echo -n "evidence_snapshot_id: " && jq -r '.evidence_snapshot_id' "$DR" && \
echo -n "status: " && jq -r '.status' "$DR" && \
echo -n "stop_state: " && jq -r '.stop_state' "$DR" && \
EID_EXPECTED="blake3:9508aea26d0f15d7a233045a15e44eecff85c97fe4f2d560e92e18f26bde4e2c" && \
EID_ACTUAL="$(jq -r '.evidence_snapshot_id' "$DR")" && \
test "$EID_ACTUAL" = "$EID_EXPECTED" && \
echo "EvidenceSnapshot binding OK."
```

## Block 4, line 1011

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
set -euo pipefail

DR="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json"
EID_EXPECTED="blake3:9508aea26d0f15d7a233045a15e44eecff85c97fe4f2d560e92e18f26bde4e2c"

test -f "$DR"
jq -e '.doctor_report_id and .evidence_snapshot_id and .stop_state and .status' "$DR" >/dev/null

echo "DoctorReport file OK: $DR"
echo -n "doctor_report_id: " && jq -r '.doctor_report_id' "$DR"
echo -n "evidence_snapshot_id: " && jq -r '.evidence_snapshot_id' "$DR"
echo -n "status: " && jq -r '.status' "$DR"
echo -n "stop_state: " && jq -r '.stop_state' "$DR"

EID_ACTUAL="$(jq -r '.evidence_snapshot_id' "$DR")"
test "$EID_ACTUAL" = "$EID_EXPECTED"
echo "EvidenceSnapshot binding OK."
```

## Block 5, line 1044

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && jq -r '.doctor_report_id,.evidence_snapshot_id,.status,.stop_state' evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json
```

## Block 6, line 1067

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
DR="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq -r '
  "TOP_LEVEL_KEYS:",
  (keys | sort | join("\n")),
  "----",
  "STOP_STATE_CANDIDATES:",
  (paths(scalars) as $p
   | ($p | join(".")) as $k
   | (getpath($p)) as $v
   | select($k | test("stop|state|status|outcome|result"; "i"))
   | "\($k)=\($v|tostring)")
' "$DR" | sed -n '1,220p'
```

## Block 7, line 1333

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
DR="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq -r '
  "FINDINGS_COUNT=\(.findings|length)",
  "STOP_STATE_COUNTS:",
  (.findings
    | group_by(.stop_state)
    | map({stop_state: (.[0].stop_state // "MISSING"), count: length})
    | sort_by(.stop_state)
    | .[]
    | "\(.stop_state)=\(.count)")
' "$DR"
```

## Block 8, line 1383

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
DR="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq -c '
  .findings
  | to_entries[]
  | select(.value.stop_state == "UNKNOWN")
  | {index: .key, finding: .value}
' "$DR"
```

## Block 9, line 1428

```bash
# suspects.txt = the pasted output (one item per line)
perl -ne '
  if (/duration_cluster:n=(\d+)/) {
    $n=$1; print "$n\t$_";
  }
' suspects.txt | sort -n | head -n 50
```

## Block 10, line 1445

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

EID="blake3:e66f42ac9601321399a46a7e202d78fe04f197dd27fc01ed17ae3217b429295a"

F="$(grep -RIl "\"$EID\"" evidence_store/objects/blake3 | head -n 1)"
echo "EVIDENCE_OBJECT_FILE=$F"

jq '{
  evidence_object_id,
  file: .file_info.path,
  bytes: .file_info.size_bytes,
  media: .media_info,
  fingerprints: .fingerprints,
  evidence_snapshot_id,
  policy_snapshot_id,
  toolchain_manifest_id,
  schema_version
}' "$F"
```

## Block 11, line 1516

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq -r '.findings[] | select(.finding_type=="EPISODIC_RUNTIME_CANDIDATE") | .debug_line' \
evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json \
> suspects.txt
```

## Block 12, line 1527

```bash
perl -ne '
  if (/duration_cluster:n=(\d+)/) {
    $n=$1; print "$n\t$_";
  }
' suspects.txt | sort -n | head -n 50
```

## Block 13, line 1559

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
echo "=== suspects.txt lines ===" && wc -l suspects.txt && \
echo "=== first 20 lines ===" && sed -n '1,20p' suspects.txt && \
echo "=== any duration_cluster? ===" && rg -n 'duration_cluster' suspects.txt || true && \
echo "=== any duration_cluster:n=### ? ===" && rg -n 'duration_cluster:n=' suspects.txt || true
```

## Block 14, line 1574

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq -r '
  "=== findings count ===",
  (.findings|length),
  "=== finding_type histogram ===",
  (.findings | map(.finding_type) | group_by(.) | map("\(.[0])\t\(length)"))[],
  "=== findings[0] keys ===",
  (.findings[0] | keys_unsorted | @json),
  "=== sample finding ===",
  (.findings[0] | @json)
' evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json | sed -n '1,200p'
```

## Block 15, line 1610

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq -r '
  "=== top-level keys ===",
  (keys_unsorted | @json),
  "",
  "=== findings count (if present) ===",
  (if has("findings") then (.findings|length) else "NO .findings" end),
  "",
  "=== finding_type histogram (if findings present) ===",
  (if has("findings") then
     (.findings | map(.finding_type // "MISSING_finding_type")
      | group_by(.) | map("\(.[0])\t\(length)"))[]
   else
     "NO .findings"
   end),
  "",
  "=== first finding (if present) ===",
  (if has("findings") and (.findings|length>0) then (.findings[0] | @json) else "NO findings[0]" end)
' evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json | sed -n '1,220p'
```

## Block 16, line 1634

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --no-heading 'EPISODIC_RUNTIME_CANDIDATE|runtime_candidate|duration_cluster|episodic' \
evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json || true
```

## Block 17, line 1690

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq -r '
  "=== finding_code histogram ===",
  (.findings
   | map(.finding_code // "MISSING_finding_code")
   | group_by(.)
   | map("\(.[0])\t\(length)"))[]
' evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json | sed -n '1,200p'
```

## Block 18, line 1739

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --fixed-strings "finding_type" src/aletheia_forensis/operator && \
rg -n --fixed-strings "finding_code" src/aletheia_forensis/operator
```

## Block 19, line 1805

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --fixed-strings "finding_type" src/aletheia_forensis && \
echo "-----" && \
rg -n --fixed-strings "finding_code" src/aletheia_forensis
```

## Block 20, line 1821

```bash
jq -r '
  (.findings
   | map((.finding_type // .finding_code) // "MISSING_TYPE_OR_CODE")
   | group_by(.)
   | map("\(.[0])\t\(length)"))[]
' evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json
```

## Block 21, line 1855

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq -r '
  "schema_id: \(.schema_id)",
  "schema_version: \(.schema_version)",
  "toolchain_manifest_id: \(.toolchain_manifest_id)"
' evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json
```

## Block 22, line 1866

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
SID="$(jq -r .schema_id evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json)" && \
echo "SID=$SID" && \
rg -n --fixed-strings -- "$SID" -S .
```

## Block 23, line 1918

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

R="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json"

jq -r '
  (.referenced_artifacts // .artifacts // .inputs // .evidence_objects // empty)
  | .[]
  | select(.schema_key=="evidence_object" and .authoritative==true)
  | .artifact_id
' "$R" | sort | uniq -c | sort -nr | head -n 40
```

## Block 24, line 1938

```bash
jq -r '.evidence_snapshot_id' "$R"
```

## Block 25, line 1944

```bash
EID="blake3:df1e615069d85c4bddce8a11a5590c46308eb3be417e4b6d771dbe224439ec47"

# Find the snapshot file that contains the snapshot id (works even if you don't know the exact folder)
SNAP_ID="$(jq -r '.evidence_snapshot_id' "$R")"
SNAP_FILE="$(rg -n --fixed-strings -- "$SNAP_ID" evidence_store/snapshots -l | head -n 1)"
echo "SNAP_FILE=$SNAP_FILE"

# Show all file paths (or entries) that map to that same evidence_object_id
jq -r --arg EID "$EID" '
  (.entries // .items // .evidence_entries // [])
  | map(select(.evidence_object_id==$EID))
  | .[]
  | (.path // .file_path // .rel_path // .source_path // tostring)
' "$SNAP_FILE"
```

## Block 26, line 2051

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

R="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json"
ID="blake3:16befe888c4a29419ceafefde30db6c6a0983c7a56c86f29a029d0637740b3af"

jq -c --arg id "$ID" '
  def parent_path($p): ($p[0:(($p|length)-1)]);
  [ paths(scalars) as $p
    | select(getpath($p) == $id)
    | {path: $p, parent: parent_path($p), container: getpath(parent_path($p))}
  ]
' "$R" | jq .
```

## Block 27, line 3170

```bash
F="PATH/TO/THE_JSON_YOU_VALIDATED.json"

jq -r '
  .findings
  | to_entries[]
  | {idx: .key, refs: (.value.authoritative_refs // [])}
  | .dups = (
      .refs
      | group_by(.)
      | map(select(length > 1) | {id: .[0], count: length})
    )
  | select(.dups | length > 0)
  | "finding[\(.idx)] dup_count=\(.dups|length) dups=\(.dups|@json)"
' "$F"
```

## Block 28, line 3224

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# If you already know the path, just set it:
F="evidence_store/operator_reports/blake3_<SOMEID>.json"
```

## Block 29, line 3233

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
F="$(ls -t evidence_store/operator_reports/blake3_*.json | head -n 1)"
echo "F=$F"
```

## Block 30, line 3241

```bash
jq -r '
  .findings
  | to_entries[]
  | {idx: .key, refs: (.value.authoritative_refs // [])}
  | .dups = (
      .refs
      | group_by(.)
      | map(select(length > 1) | {id: .[0], count: length})
    )
  | select(.dups | length > 0)
  | "finding[\(.idx)] dup_count=\(.dups|length) dups=\(.dups|@json)"
' "$F"
```

## Block 31, line 3258

```bash
jq -r '.status, .stop_state, (.findings|length)' "$F"
```

## Block 32, line 3278

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/blake3_8edaa909d09140eea25f4944a47c499c8b0ab177dd8570c143c9d0c9aaf4bb86.json" && \
jq -r '
  .findings
  | to_entries[]
  | {idx: .key, refs: (.value.authoritative_refs // [])}
  | .dups = (
      .refs
      | group_by(.)
      | map(select(length > 1) | {id: .[0], count: length})
    )
  | select(.dups | length > 0)
  | "finding[\(.idx)] dup_count=\(.dups|length) dups=\(.dups|@json)"
' "$F"
```

## Block 33, line 3320

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/blake3_8edaa909d09140eea25f4944a47c499c8b0ab177dd8570c143c9d0c9aaf4bb86.json" && \
echo "TOP-LEVEL KEYS:" && jq 'keys' "$F" && \
echo "FINDINGS TYPE:" && jq -r '.findings | type' "$F"
```

## Block 34, line 3329

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/blake3_8edaa909d09140eea25f4944a47c499c8b0ab177dd8570c143c9d0c9aaf4bb86.json" && \
jq -r '
  paths(scalars)
  | select(.[-1] == "authoritative_refs")
  | @json
' "$F"
```

## Block 35, line 3383

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ls -t evidence_store/doctor_reports/blake3_*.json 2>/dev/null | head -n 5
```

## Block 36, line 3390

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
find evidence_store -type f -name '*.json' -print0 \
| xargs -0 -n 50 sh -c '
  for f in "$@"; do
    if jq -e "has(\"findings\")" "$f" >/dev/null 2>&1; then
      echo "$f"
    fi
  done
' sh \
| head -n 20
```

## Block 37, line 3408

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="PUT/THE/DOCTOR_REPORT.json" && \
jq -r '
  .findings
  | to_entries[]
  | {idx: .key, refs: (.value.authoritative_refs // [])}
  | .dups = (
      .refs
      | group_by(.)
      | map(select(length > 1) | {id: .[0], count: length})
    )
  | select(.dups | length > 0)
  | "finding[\(.idx)] dup_count=\(.dups|length) dups=\(.dups|@json)"
' "$F"
```

## Block 38, line 3458

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="$(ls -t evidence_store/operator_reports/dr_*.json | head -n 1)" && \
echo "F=$F" && \
jq -r '
  .findings
  | to_entries[]
  | {idx: .key, refs: (.value.authoritative_refs // [])}
  | .dups = (
      .refs
      | sort
      | group_by(.)
      | map(select(length > 1) | {id: .[0], count: length})
    )
  | select(.dups | length > 0)
  | "finding[\(.idx)] dup_count=\(.dups|length) dups=\(.dups|@json)"
' "$F"
```

## Block 39, line 3511

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq -r '
  "findings_type=" + (.findings|type),
  "findings_len=" + ((.findings|length) | tostring)
' "$F"
```

## Block 40, line 3522

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq -r '
  .findings
  | to_entries[]
  | {idx: .key, n: ((.value.authoritative_refs // []) | length)}
  | "finding[\(.idx)] refs=\(.n)"
' "$F" | head -n 50
```

## Block 41, line 3617

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq -r '
  def n: ((.authoritative_refs // []) | length);

  "REFCOUNT HISTOGRAM:",
  (.findings
    | map(. as $f | ($f | n))
    | sort
    | group_by(.)
    | map({refs: .[0], count: length})
    | .[]
    | "\(.refs)\t\(.count)"
  ),

  "---- NON-1 REF FINDINGS (idx refs) ----",
  (.findings
    | to_entries[]
    | select(((.value.authoritative_refs // []) | length) != 1)
    | "\(.key)\t\(((.value.authoritative_refs // [])|length))"
  )
' "$F" | sed -n '1,200p'
```

## Block 42, line 3644

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq -r '
  .findings
  | to_entries[]
  | {idx: .key, refs: (.value.authoritative_refs // [])}
  | .dups = (
      (.refs | sort)
      | group_by(.)
      | map(select(length > 1) | {id: .[0], count: length})
    )
  | select(.dups | length > 0)
  | "finding[\(.idx)] dups=\(.dups|@json)"
' "$F"
```

## Block 43, line 3928

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq -r '
  def refs: (.authoritative_refs // []);

  # Build (ref -> list of finding indices that mention it)
  [ .findings
    | to_entries[]
    | . as $e
    | ($e.value | refs | unique)[] as $r
    | {ref: $r, idx: ($e.key|tonumber)}
  ]
  | sort_by(.ref)
  | group_by(.ref)
  | map({ref: .[0].ref, count: length, idxs: (map(.idx) | sort)})
  | map(select(.count > 1))
  | sort_by(-.count)
  | .[:50]
  | .[]
  | "ref=\(.ref) count=\(.count) idxs=\(.idxs|@json)"
' "$F"
```

## Block 44, line 3960

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq -r '
  .findings
  | to_entries[]
  | map({idx: .key, n: ((.value.authoritative_refs // [])|length)})
  | sort_by(-.n)
  | .[:10]
  | .[]
  | "idx=\(.idx) refs=\(.n)"
' "$F"
```

## Block 45, line 3976

```bash
jq '.findings[IDX] | {title, kind, severity, message, authoritative_refs_len: ((.authoritative_refs//[])|length)}' "$F"
```

## Block 46, line 4094

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq -r '
  .findings
  | to_entries
  | map({idx: (.key|tonumber), n: ((.value.authoritative_refs // []) | length)})
  | sort_by(-.n)
  | .[:15]
  | .[]
  | "idx=\(.idx)\trefs=\(.n)"
' "$F"
```

## Block 47, line 4116

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
IDX=1115 && \
jq --argjson i "$IDX" '
  .findings[$i]
  | {
      idx: $i,
      kind,
      severity,
      title,
      message,
      authoritative_refs_len: ((.authoritative_refs // [])|length)
    }
' "$F"
```

## Block 48, line 4135

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
IDX=1115 && \
jq -r --argjson i "$IDX" '
  .findings[$i].authoritative_refs
  | {
      len: length,
      head: .[:10],
      tail: .[-10:]
    }
  | @json
' "$F"
```

## Block 49, line 4173

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
HUB=1115 && \
jq -r --argjson hub "$HUB" '
  def refs: (.authoritative_refs // []) | unique;

  [ .findings
    | to_entries[]
    | . as $e
    | ($e.value | refs)[] as $r
    | {ref: $r, idx: ($e.key|tonumber)}
  ]
  | sort_by(.ref)
  | group_by(.ref)
  | map({ref: .[0].ref, idxs: (map(.idx)|unique|sort), count: length})
  | map(select(.count > 1))
  | {
      dup_refs_total: length,
      dup_refs_with_hub: (map(select(.idxs | index($hub))) | length),
      dup_refs_without_hub: (map(select((.idxs | index($hub))|not)) | length)
    }
  | @json
' "$F"
```

## Block 50, line 4283

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
IDX=1115 && \
jq --argjson i "$IDX" '
  .findings[$i] | {keys: (keys | sort), finding: .}
' "$F"
```

## Block 51, line 4304

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq -r '
  [
    .report_id,
    (.evidence_snapshot_id // "NO_evidence_snapshot_id"),
    (.policy_snapshot_id // "NO_policy_snapshot_id"),
    (.toolchain_manifest_id // "NO_toolchain_manifest_id"),
    (.plan_id // "NO_plan_id")
  ] | @tsv
' "$F"
```

## Block 52, line 4320

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
EID="$(jq -r '.evidence_snapshot_id' evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json)" && \
SNAP="$(printf '%s\n' evidence_store/snapshots/blake3/*/*.json | rg -n --fixed-strings -- "$EID" -l | head -n 1)" && \
echo "EID=$EID" && echo "SNAP=$SNAP" && \
jq -r '
  {
    evidence_snapshot_id,
    n_objects: ((.evidence_object_ids // .evidence_objects // []) | length)
  } | @json
' "$SNAP"
```

## Block 53, line 4342

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq -r '
  .findings
  | (length - 5) as $s
  | range($s; length)
  | . as $i
  | "idx=\($i)\tsev=\(.findings[$i].severity // "NULL")\tkind=\(.findings[$i].kind // "NULL")\trefs=\(((.findings[$i].authoritative_refs // [])|length))\ttitle=\(.findings[$i].title // "NULL")"
' "$F"
```

## Block 54, line 4363

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --hidden -- "authoritative_refs" src/aletheia_forensis/operator src/aletheia_forensis/runners src/aletheia_forensis/termination src/aletheia_forensis/advisory
```

## Block 55, line 4370

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --hidden -- "(severity|WARNING)" src/aletheia_forensis/operator src/aletheia_forensis/runners
```

## Block 56, line 4395

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
IDX=1115 && \
jq --argjson i "$IDX" '
  .findings[$i] | {keys: (keys | sort), finding: .}
' "$F"
```

## Block 57, line 4419

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
EID="blake3:e6915e4d3349f78d7bf7bf8c97d93282fa929e9b16eb5801626b08a8ddb11eaa" && \
F="$(grep -RIl "\"$EID\"" evidence_store/objects/blake3 | head -n 1)" && \
echo "EVIDENCE_OBJECT_FILE=$F" && \
jq . "$F"
```

## Block 58, line 4471

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
EID="blake3:e6915e4d3349f78d7bf7bf8c97d93282fa929e9b16eb5801626b08a8ddb11eaa" && \
jq -r --arg id "$EID" '
  .findings
  | to_entries[]
  | select((.value.authoritative_refs // []) | index($id))
  | "finding[\(.key)] severity=\(.value.severity) code=\(.value.finding_code)"
' "$F"
```

## Block 59, line 4509

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq '
  .findings["1018"],
  .findings["1115"]
' "$F"
```

## Block 60, line 4536

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq -r '
  .findings[]
  | select(.finding_code=="POSSIBLE_SAME_RUNTIME" or .finding_code=="POSSIBLE_EPISODIC_CONTENT")
  | "id=\(.finding_id // "NA") idx=\(.finding_index // "NA") code=\(.finding_code) severity=\(.severity)"
' "$F"
```

## Block 61, line 4547

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq '
  .findings[]
  | select(.finding_code=="POSSIBLE_SAME_RUNTIME" or .finding_code=="POSSIBLE_EPISODIC_CONTENT")
' "$F"
```

## Block 62, line 5271

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq '.findings[1115]' "$F" | sed -n '1,200p'
```

## Block 63, line 5501

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq '
  .findings[1115]
  | .authoritative_refs_count = (.authoritative_refs | length)
  | del(.authoritative_refs)
' "$F"
```

## Block 64, line 5546

```bash
awk '
  /duration_cluster:n=/ {
    # capture n/min/max
    n=""; min=""; max="";
    if (match($0, /duration_cluster:n=([0-9]+)/, a)) n=a[1];
    if (match($0, /min=([0-9.]+)/, b)) min=b[1];
    if (match($0, /max=([0-9.]+)/, c)) max=c[1];
    # keep current cluster header
    hdr=$0;
    next;
  }
  /\/movies\// && hdr != "" {
    # print sortable record: n, span, min, max, path, header
    span = (max-min);
    printf("%6d\t%9.3f\t%9.3f\t%9.3f\t%s\t%s\n", n, span, min, max, $0, hdr);
  }
' clusters.txt | sort -n -k1,1 -k2,2 | head -n 50
```

## Block 65, line 5612

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq -r '
  .findings[]
  | select(.finding_code=="POSSIBLE_SAME_RUNTIME")
  | .debug_line // empty
' "$F" > clusters.txt
```

## Block 66, line 5624

```bash
wc -l clusters.txt
```

## Block 67, line 5642

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
set -euo pipefail && \
echo "== top-level keys ==" && jq -r 'keys[]' "$F" && \
echo && \
echo "== candidate arrays present? ==" && \
jq -r '
  [
    (has("findings")|tostring),
    (has("errors")|tostring),
    (has("skipped")|tostring),
    (has("items")|tostring),
    (has("results")|tostring)
  ] | @tsv
' "$F" | awk 'BEGIN{print "findings\terrors\tskipped\titems\tresults"}{print}' && \
echo && \
echo "== scan for duration_cluster anywhere ==" && \
jq -r '.. | strings | select(test("duration_cluster:n="))' "$F" | head -n 50
```

## Block 68, line 5676

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
rg -n "duration_cluster:n=" "$F" | head -n 50
```

## Block 69, line 5686

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
rg -n "duration_cluster:n=" "$F" > clusters.txt && \
wc -l clusters.txt && \
head -n 5 clusters.txt
```

## Block 70, line 5697

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
rg -n "duration_cluster:n=" -n -C 0 "$F" | cut -d: -f1 | head -n 200 | \
while read -r ln; do
  sed -n "${ln}p;$(($ln+120))q" "$F" | rg "/movies/"
done > movies_near_clusters.txt && \
wc -l movies_near_clusters.txt && \
head -n 20 movies_near_clusters.txt
```

## Block 71, line 5723

```bash
FILE="evidence_store/operator_reports/<that_report>.json"

jq '.artifacts | length' "$FILE"
jq -r '.status, .stop_state' "$FILE"
```

## Block 72, line 5731

```bash
jq '.artifacts[:20]' "$FILE"
```

## Block 73, line 5736

```bash
jq -c '.artifacts[]' "$FILE" | head -n 50
```

## Block 74, line 5742

```bash
jq -r '.artifacts[].artifact_id' "$FILE" \
  | sort \
  | uniq -c \
  | sort -nr \
  | head -n 50
```

## Block 75, line 5752

```bash
jq -c '.artifacts[]' "$FILE" > /tmp/artifacts.jsonl
wc -l /tmp/artifacts.jsonl
```

## Block 76, line 5777

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

FILE="$(ls -t evidence_store/operator_reports/dr_*.json | head -n 1)"

echo "FILE=$FILE"

jq -r '.doctor_report_id, .status, .stop_state' "$FILE"
```

## Block 77, line 5840

```bash
jq -r '.evidence_snapshot_id, .policy_snapshot_id' "$FILE"
```

## Block 78, line 5864

```bash
EID="$(jq -r '.evidence_snapshot_id' "$FILE")"
rg -n --fixed-strings -- "$EID" evidence_store/operator_reports | head -n 50
```

## Block 79, line 5872

```bash
jq -r '.status, .stop_state' that_blake3_report.json
```

## Block 80, line 5890

```bash
FILE="PATH/TO/that.json"

# If the array is the whole document, use: jq -r '.[].artifact_id' "$FILE"
# If it is under a key, use: jq -r '.artifacts[].artifact_id' "$FILE"

jq -r '.[].artifact_id' "$FILE" \
  | sort \
  | uniq -c \
  | awk '$1>1{print}'
```

## Block 81, line 5906

```bash
jq -r '.[].artifact_id' "$FILE" \
  | sort \
  | uniq -c \
  | sort -nr \
  | head -n 50
```

## Block 82, line 5949

```bash
FILE="PATH/TO/that.json"

jq -r '.[].artifact_id' "$FILE" \
  | sort \
  | uniq -c \
  | awk '$1>1'
```

## Block 83, line 5962

```bash
jq -r '.[].artifact_id' "$FILE" \
  | sort \
  | uniq -c \
  | awk '$1>1' \
  | head -n 20
```

## Block 84, line 5991

```bash
FILE="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json"

jq -r '.findings[].authoritative_refs[]?' "$FILE" \
  | sort \
  | uniq -c \
  | awk '$1>1' \
  | head -n 20
```

## Block 85, line 6066

```bash
FILE="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json"

jq -r '
  (.findings[1115].authoritative_refs // []) as $big
  | (.findings[1018].authoritative_refs // [])
  | map(select(. as $r | $big | index($r)))
  | length
' "$FILE"
```

## Block 86, line 6103

```bash
FILE="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json"

jq -r '
  def n(a): (a // []) | length;
  def overlap(a;b):
    (a // []) as $a
    | (b // []) as $b
    | ($a | map(select(. as $r | $b | index($r))) | length);

  (.findings[1115].authoritative_refs // []) as $big
  | (.findings[1018].authoritative_refs // []) as $small
  | overlap($small; $big) as $ov
  | [
      ("ov=" + ($ov|tostring)),
      ("n1018=" + (n($small)|tostring)),
      ("n1115=" + (n($big)|tostring)),
      ("ov/n1018=" + ((($ov|tonumber) / (n($small)|tonumber))|tostring)),
      ("ov/n1115=" + ((($ov|tonumber) / (n($big)|tonumber))|tostring))
    ]
  | .[]
' "$FILE"
```

## Block 87, line 6183

```bash
FILE="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json"
jq '
  {i:1018, f:.findings[1018]},
  {i:1115, f:.findings[1115]}
' "$FILE"
```

## Block 88, line 6331

```bash
FILE="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json"

jq -r '
  [.findings[]
   | select(.finding_code=="POSSIBLE_EPISODIC_CONTENT")
  ] | length
' "$FILE"
```

## Block 89, line 6365

```bash
FILE="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json"

jq -r '
  .findings[]
  | select(.finding_code=="POSSIBLE_EPISODIC_CONTENT")
  | .authoritative_refs[]
' "$FILE" \
| head -n 50 \
| while read EID; do
    grep -RIl "\"$EID\"" evidence_store/objects/blake3
  done \
| xargs -I{} jq -r ".source_path // .path // empty" {} 2>/dev/null \
| sed -E "s#/run/media/deck/20_TB/media_library/tv/([^/]+)/.*#\1#" \
| sort | uniq -c | head -n 30
```

## Block 90, line 6423

```bash
FILE="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json"

jq -r '
  .findings[]
  | select((.finding_code // .code // .id // "") | tostring | contains("EPISOD"))
  | {finding_code:(.finding_code // .code // .id), keys:(keys|sort), sample: .}
' "$FILE" | head -n 80
```

## Block 91, line 6435

```bash
jq -r '
  .findings[]
  | select((.finding_code // .code // .id // "") | tostring | contains("EPISOD"))
  | .. | arrays
  | map(select(type=="string"))
  | .[]
' "$FILE" | head -n 50
```

## Block 92, line 6449

```bash
EID="$(jq -r '
  .findings[]
  | select((.finding_code // .code // .id // "") | tostring | contains("EPISOD"))
  | .. | arrays
  | map(select(type=="string"))
  | .[0]
' "$FILE")"

echo "EID=$EID"
grep -RIl "\"$EID\"" evidence_store/objects/blake3 | head
```

## Block 93, line 6463

```bash
grep -RIl "\"$EID\"" evidence_store/objects/blake3 | head -n 5 \
| while read F; do
    echo "---- $F"
    jq -r '
      [
        "source_path="+(.source_path // ""),
        "path="+(.path // ""),
        "original_path="+(.original_path // ""),
        "ingest_path="+(.ingest_path // ""),
        "uri="+(.uri // "")
      ] | .[]
    ' "$F"
  done
```

## Block 94, line 6646

```bash
FILE="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json"
EID="$(jq -r '.findings[] | select(.finding_code=="POSSIBLE_EPISODIC_CONTENT") | .authoritative_refs[0]' "$FILE")"
HEX="${EID#blake3:}"

echo "EID=$EID"
echo "HEX=$HEX"

# search both objects and any other plausible stores (snapshots, indexes, etc.)
rg -n --hidden --no-ignore-vcs "$HEX" evidence_store | head -n 50
```

## Block 95, line 6663

```bash
MATCHFILE="PUT_THE_PATH_FROM_RG_HERE"

jq -r '
  paths(scalars) as $p
  | getpath($p) as $v
  | select($v|type=="string")
  | select($v|test("^/run/media/deck/20_TB/media_library/tv/"))
  | "PATH_KEY=" + ($p|map(tostring)|join(".")) + "\nPATH_VAL=" + $v + "\n"
' "$MATCHFILE" | head -n 40
```

## Block 96, line 6722

```
file_hash (blake3 of raw bytes) is identical
```

## Block 97, line 6739

```bash
jq -r '.findings[].authoritative_refs[]?' "$FILE" \
  | sort \
  | uniq -c \
  | awk '$1>1'
```

## Block 98, line 6763

```bash
find /run/media/deck/20_TB/media_library -type f -print0 \
| xargs -0 -n1 blake3 \
| sort \
| awk '{print $1}' \
| uniq -c \
| awk '$1>1'
```

## Block 99, line 6782

```bash
find /run/media/deck/20_TB/media_library -type f -print0 \
| xargs -0 -n1 blake3 \
| sort > all_hashes.txt

awk '{print $1}' all_hashes.txt | uniq -d > dup_hashes.txt

grep -Ff dup_hashes.txt all_hashes.txt
```

## Block 100, line 6843

```bash
find /run/media/deck/20_TB/media_library -type f -print0 \
| xargs -0 -n1 blake3 \
| sort \
| awk '{print $1}' \
| uniq -d \
| wc -l
```

## Block 101, line 6887

```bash
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import os
from pathlib import Path
from blake3 import blake3
from collections import defaultdict

root = Path("/run/media/deck/20 TB")

hash_counts = defaultdict(int)

for p in root.rglob("*"):
    if p.is_file():
        h = blake3()
        with p.open("rb") as f:
            for chunk in iter(lambda: f.read(1024*1024), b""):
                h.update(chunk)
        hash_counts[h.hexdigest()] += 1

dupes = sum(1 for v in hash_counts.values() if v > 1)
print(dupes)
PY
```

## Block 102, line 6936

```
/run/media/deck/20 TB/media_library
```

## Block 103, line 6944

```bash
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from pathlib import Path
from blake3 import blake3
from collections import defaultdict

root = Path("/run/media/deck/20 TB/media_library")

counts = defaultdict(int)

for p in root.rglob("*"):
    if p.is_file():
        h = blake3()
        with p.open("rb") as f:
            for chunk in iter(lambda: f.read(1024*1024), b""):
                h.update(chunk)
        counts[h.hexdigest()] += 1

dupes = sum(1 for v in counts.values() if v > 1)
print(dupes)
PY
```

## Block 104, line 6983

```bash
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from pathlib import Path
from blake3 import blake3
from collections import defaultdict

root = Path("/run/media/deck/20_TB/media_library")

counts = defaultdict(int)

for p in root.rglob("*"):
    if p.is_file():
        h = blake3()
        with p.open("rb") as f:
            for chunk in iter(lambda: f.read(1024*1024), b""):
                h.update(chunk)
        counts[h.hexdigest()] += 1

dupes = sum(1 for v in counts.values() if v > 1)
print(dupes)
PY
```

## Block 105, line 7031

```bash
ROOT="/run/media/deck/20_TB/media_library"
OUT="/run/media/deck/20_TB/dupe_candidates_suffix_parens.txt"

# Match any path component that ends with " (number)" optionally before extension.
# Examples: "Movie (2008) (1).mkv" or "/Show Name (2)/Season 01/..."
find "$ROOT" -print0 \
| python3 - <<'PY' > "$OUT"
import os, re, sys
pat = re.compile(r'(?:^|/)[^/]* \(\d+\)(?:\.[^/]*)?$')  # " (N)" at end of a path component
for b in sys.stdin.buffer.read().split(b'\0'):
    if not b: continue
    p = b.decode('utf-8', 'surrogateescape')
    if pat.search(p):
        print(p)
PY

echo "Wrote: $OUT"
wc -l "$OUT"
```

## Block 106, line 7058

```bash
ROOT="/run/media/deck/20_TB/media_library"
OUT="/run/media/deck/20_TB/dupe_candidates_year_bumped_folders.txt"

python3 - <<'PY' > "$OUT"
from pathlib import Path
import re
from collections import defaultdict

root = Path("/run/media/deck/20_TB/media_library")

# Heuristic: folder names like "Some Title (2008)"
rx = re.compile(r'^(?P<title>.+?) \((?P<year>\d{4})\)$')

# Map: (parent_dir, base_title) -> list of (year, folder_path)
groups = defaultdict(list)

# Scan all directories; if too slow, restrict depth or known movie root.
for d in root.rglob("*"):
    if not d.is_dir():
        continue
    m = rx.match(d.name)
    if not m:
        continue
    title = m.group("title").strip()
    year = int(m.group("year"))
    groups[(str(d.parent), title)].append((year, str(d)))

# For each title group with multiple years: keep the smallest year, quarantine the rest.
for (parent, title), items in sorted(groups.items()):
    if len(items) < 2:
        continue
    items.sort()  # by year
    keep_year, keep_path = items[0]
    # Only flag if years look like "bumped dupes": consecutive-ish within 5 years.
    years = [y for y,_ in items]
    if max(years) - min(years) <= 5:
        for y, p in items[1:]:
            print(p)
PY

echo "Wrote: $OUT"
wc -l "$OUT"
```

## Block 107, line 7111

```bash
QUAR="/run/media/deck/20_TB/_QUARANTINE_DUPES_$(date +%Y%m%d_%H%M%S)"
mkdir -p "$QUAR"

LIST="/run/media/deck/20_TB/dupe_candidates_suffix_parens.txt"
# or: LIST="/run/media/deck/20_TB/dupe_candidates_year_bumped_folders.txt"

python3 - <<'PY'
import os, shutil
from pathlib import Path

quar = Path(os.environ["QUAR"])
lst  = Path(os.environ["LIST"])

with lst.open("r", encoding="utf-8", errors="surrogateescape") as f:
    paths = [line.rstrip("\n") for line in f if line.strip()]

# Move in stable order; preserve basename collisions by nesting under original absolute-ish path
for p in sorted(paths):
    src = Path(p)
    if not src.exists():
        continue
    rel = src.as_posix().lstrip("/")  # safe-ish namespace under quarantine
    dst = quar / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    print(f"MOVE: {src} -> {dst}")
    shutil.move(str(src), str(dst))
PY
```

## Block 108, line 7143

```bash
export QUAR LIST
```

## Block 109, line 7198

```bash
ps aux | grep python
```

## Block 110, line 7206

```bash
find /run/media/deck/20_TB/media_library -type f | wc -l
```

## Block 111, line 7222

```bash
ROOT="/run/media/deck/20_TB/media_library"
OUT="/run/media/deck/20_TB/dupe_candidates_suffix_parens.txt"

find "$ROOT" -regextype posix-extended \
  -regex '.* \([0-9]+\)(\.[^/]+)?$' \
  > "$OUT"

wc -l "$OUT"
```


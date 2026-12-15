# DoctorReport identity, schema, stop states and query results

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9p. AI Operator _ Library Doctor_698e5ff7-6b8c-8332-ba37-5df3b49ac3a8.raw.json` (blob `6f1505932ff9bb5d91cad36396edcb12f3d2840e`); Markdown blob `78e81b3cf500d153f509ce1a380f464b56314448`. Historical evidence only, not new authorization or runtime certification.

## Source user message `94484265-e400-4fb8-802d-f7667a4a7fcd`

(1)(deck@steamdeck ~)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && jq -r '.doctor_report_id,.evidence_snapshot_id,.status,.stop_state' evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json
dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e
blake3:9508aea26d0f15d7a233045a15e44eecff85c97fe4f2d560e92e18f26bde4e2c
null
null
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f0c0c6b0-58f9-476e-9f17-c8ece6503df1`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
TOP_LEVEL_KEYS:
determinism
doctor_report_id
evidence_snapshot_id
findings
inputs
operator_scope
policy_snapshot_id
schema_id
schema_version
toolchain_manifest_id
----
STOP_STATE_CANDIDATES:
findings.0.stop_state=BLOCKED_HUMAN
findings.1.stop_state=BLOCKED_HUMAN
findings.2.stop_state=BLOCKED_HUMAN
findings.3.stop_state=BLOCKED_HUMAN
findings.4.stop_state=BLOCKED_HUMAN
findings.5.stop_state=BLOCKED_HUMAN
findings.6.stop_state=BLOCKED_HUMAN
findings.7.stop_state=BLOCKED_HUMAN
findings.8.stop_state=BLOCKED_HUMAN
findings.9.stop_state=BLOCKED_HUMAN
findings.10.stop_state=BLOCKED_HUMAN
findings.11.stop_state=BLOCKED_HUMAN
findings.12.stop_state=BLOCKED_HUMAN
findings.13.stop_state=BLOCKED_HUMAN
findings.14.stop_state=BLOCKED_HUMAN
findings.15.stop_state=BLOCKED_HUMAN
findings.16.stop_state=BLOCKED_HUMAN
findings.17.stop_state=BLOCKED_HUMAN
findings.18.stop_state=BLOCKED_HUMAN
findings.19.stop_state=BLOCKED_HUMAN
findings.20.stop_state=BLOCKED_HUMAN
findings.21.stop_state=BLOCKED_HUMAN
findings.22.stop_state=BLOCKED_HUMAN
findings.23.stop_state=BLOCKED_HUMAN
findings.24.stop_state=BLOCKED_HUMAN
findings.25.stop_state=BLOCKED_HUMAN
findings.26.stop_state=BLOCKED_HUMAN
findings.27.stop_state=BLOCKED_HUMAN
findings.28.stop_state=BLOCKED_HUMAN
findings.29.stop_state=BLOCKED_HUMAN
findings.30.stop_state=BLOCKED_HUMAN
findings.31.stop_state=BLOCKED_HUMAN
findings.32.stop_state=BLOCKED_HUMAN
findings.33.stop_state=BLOCKED_HUMAN
findings.34.stop_state=BLOCKED_HUMAN
findings.35.stop_state=BLOCKED_HUMAN
findings.36.stop_state=BLOCKED_HUMAN
findings.37.stop_state=BLOCKED_HUMAN
findings.38.stop_state=BLOCKED_HUMAN
findings.39.stop_state=BLOCKED_HUMAN
findings.40.stop_state=BLOCKED_HUMAN
findings.41.stop_state=BLOCKED_HUMAN
findings.42.stop_state=BLOCKED_HUMAN
findings.43.stop_state=BLOCKED_HUMAN
findings.44.stop_state=BLOCKED_HUMAN
findings.45.stop_state=BLOCKED_HUMAN
findings.46.stop_state=BLOCKED_HUMAN
findings.47.stop_state=BLOCKED_HUMAN
findings.48.stop_state=BLOCKED_HUMAN
findings.49.stop_state=BLOCKED_HUMAN
findings.50.stop_state=BLOCKED_HUMAN
findings.51.stop_state=BLOCKED_HUMAN
findings.52.stop_state=BLOCKED_HUMAN
findings.53.stop_state=BLOCKED_HUMAN
findings.54.stop_state=BLOCKED_HUMAN
findings.55.stop_state=BLOCKED_HUMAN
findings.56.stop_state=BLOCKED_HUMAN
findings.57.stop_state=BLOCKED_HUMAN
findings.58.stop_state=BLOCKED_HUMAN
findings.59.stop_state=BLOCKED_HUMAN
findings.60.stop_state=BLOCKED_HUMAN
findings.61.stop_state=BLOCKED_HUMAN
findings.62.stop_state=BLOCKED_HUMAN
findings.63.stop_state=BLOCKED_HUMAN
findings.64.stop_state=BLOCKED_HUMAN
findings.65.stop_state=BLOCKED_HUMAN
findings.66.stop_state=BLOCKED_HUMAN
findings.67.stop_state=BLOCKED_HUMAN
findings.68.stop_state=BLOCKED_HUMAN
findings.69.stop_state=BLOCKED_HUMAN
findings.70.stop_state=BLOCKED_HUMAN
findings.71.stop_state=BLOCKED_HUMAN
findings.72.stop_state=BLOCKED_HUMAN
findings.73.stop_state=BLOCKED_HUMAN
findings.74.stop_state=BLOCKED_HUMAN
findings.75.stop_state=BLOCKED_HUMAN
findings.76.stop_state=BLOCKED_HUMAN
findings.77.stop_state=BLOCKED_HUMAN
findings.78.stop_state=BLOCKED_HUMAN
findings.79.stop_state=BLOCKED_HUMAN
findings.80.stop_state=BLOCKED_HUMAN
findings.81.stop_state=BLOCKED_HUMAN
findings.82.stop_state=BLOCKED_HUMAN
findings.83.stop_state=BLOCKED_HUMAN
findings.84.stop_state=BLOCKED_HUMAN
findings.85.stop_state=BLOCKED_HUMAN
findings.86.stop_state=BLOCKED_HUMAN
findings.87.stop_state=BLOCKED_HUMAN
findings.88.stop_state=BLOCKED_HUMAN
findings.89.stop_state=BLOCKED_HUMAN
findings.90.stop_state=BLOCKED_HUMAN
findings.91.stop_state=BLOCKED_HUMAN
findings.92.stop_state=BLOCKED_HUMAN
findings.93.stop_state=BLOCKED_HUMAN
findings.94.stop_state=BLOCKED_HUMAN
findings.95.stop_state=BLOCKED_HUMAN
findings.96.stop_state=BLOCKED_HUMAN
findings.97.stop_state=BLOCKED_HUMAN
findings.98.stop_state=BLOCKED_HUMAN
findings.99.stop_state=BLOCKED_HUMAN
findings.100.stop_state=BLOCKED_HUMAN
findings.101.stop_state=BLOCKED_HUMAN
findings.102.stop_state=BLOCKED_HUMAN
findings.103.stop_state=BLOCKED_HUMAN
findings.104.stop_state=BLOCKED_HUMAN
findings.105.stop_state=BLOCKED_HUMAN
findings.106.stop_state=BLOCKED_HUMAN
findings.107.stop_state=BLOCKED_HUMAN
findings.108.stop_state=BLOCKED_HUMAN
findings.109.stop_state=BLOCKED_HUMAN
findings.110.stop_state=BLOCKED_HUMAN
findings.111.stop_state=BLOCKED_HUMAN
findings.112.stop_state=BLOCKED_HUMAN
findings.113.stop_state=BLOCKED_HUMAN
findings.114.stop_state=BLOCKED_HUMAN
findings.115.stop_state=BLOCKED_HUMAN
findings.116.stop_state=BLOCKED_HUMAN
findings.117.stop_state=BLOCKED_HUMAN
findings.118.stop_state=BLOCKED_HUMAN
findings.119.stop_state=BLOCKED_HUMAN
findings.120.stop_state=BLOCKED_HUMAN
findings.121.stop_state=BLOCKED_HUMAN
findings.122.stop_state=BLOCKED_HUMAN
findings.123.stop_state=BLOCKED_HUMAN
findings.124.stop_state=BLOCKED_HUMAN
findings.125.stop_state=BLOCKED_HUMAN
findings.126.stop_state=BLOCKED_HUMAN
findings.127.stop_state=BLOCKED_HUMAN
findings.128.stop_state=BLOCKED_HUMAN
findings.129.stop_state=BLOCKED_HUMAN
findings.130.stop_state=BLOCKED_HUMAN
findings.131.stop_state=BLOCKED_HUMAN
findings.132.stop_state=BLOCKED_HUMAN
findings.133.stop_state=BLOCKED_HUMAN
findings.134.stop_state=BLOCKED_HUMAN
findings.135.stop_state=BLOCKED_HUMAN
findings.136.stop_state=BLOCKED_HUMAN
findings.137.stop_state=BLOCKED_HUMAN
findings.138.stop_state=BLOCKED_HUMAN
findings.139.stop_state=BLOCKED_HUMAN
findings.140.stop_state=BLOCKED_HUMAN
findings.141.stop_state=BLOCKED_HUMAN
findings.142.stop_state=BLOCKED_HUMAN
findings.143.stop_state=BLOCKED_HUMAN
findings.144.stop_state=BLOCKED_HUMAN
findings.145.stop_state=BLOCKED_HUMAN
findings.146.stop_state=BLOCKED_HUMAN
findings.147.stop_state=BLOCKED_HUMAN
findings.148.stop_state=BLOCKED_HUMAN
findings.149.stop_state=BLOCKED_HUMAN
findings.150.stop_state=BLOCKED_HUMAN
findings.151.stop_state=BLOCKED_HUMAN
findings.152.stop_state=BLOCKED_HUMAN
findings.153.stop_state=BLOCKED_HUMAN
findings.154.stop_state=BLOCKED_HUMAN
findings.155.stop_state=BLOCKED_HUMAN
findings.156.stop_state=BLOCKED_HUMAN
findings.157.stop_state=BLOCKED_HUMAN
findings.158.stop_state=BLOCKED_HUMAN
findings.159.stop_state=BLOCKED_HUMAN
findings.160.stop_state=BLOCKED_HUMAN
findings.161.stop_state=BLOCKED_HUMAN
findings.162.stop_state=BLOCKED_HUMAN
findings.163.stop_state=BLOCKED_HUMAN
findings.164.stop_state=BLOCKED_HUMAN
findings.165.stop_state=BLOCKED_HUMAN
findings.166.stop_state=BLOCKED_HUMAN
findings.167.stop_state=BLOCKED_HUMAN
findings.168.stop_state=BLOCKED_HUMAN
findings.169.stop_state=BLOCKED_HUMAN
findings.170.stop_state=BLOCKED_HUMAN
findings.171.stop_state=BLOCKED_HUMAN
findings.172.stop_state=BLOCKED_HUMAN
findings.173.stop_state=BLOCKED_HUMAN
findings.174.stop_state=BLOCKED_HUMAN
findings.175.stop_state=BLOCKED_HUMAN
findings.176.stop_state=BLOCKED_HUMAN
findings.177.stop_state=BLOCKED_HUMAN
findings.178.stop_state=BLOCKED_HUMAN
findings.179.stop_state=BLOCKED_HUMAN
findings.180.stop_state=BLOCKED_HUMAN
findings.181.stop_state=BLOCKED_HUMAN
findings.182.stop_state=BLOCKED_HUMAN
findings.183.stop_state=BLOCKED_HUMAN
findings.184.stop_state=BLOCKED_HUMAN
findings.185.stop_state=BLOCKED_HUMAN
findings.186.stop_state=BLOCKED_HUMAN
findings.187.stop_state=BLOCKED_HUMAN
findings.188.stop_state=BLOCKED_HUMAN
findings.189.stop_state=BLOCKED_HUMAN
findings.190.stop_state=BLOCKED_HUMAN
findings.191.stop_state=BLOCKED_HUMAN
findings.192.stop_state=BLOCKED_HUMAN
findings.193.stop_state=BLOCKED_HUMAN
findings.194.stop_state=BLOCKED_HUMAN
findings.195.stop_state=BLOCKED_HUMAN
findings.196.stop_state=BLOCKED_HUMAN
findings.197.stop_state=BLOCKED_HUMAN
findings.198.stop_state=BLOCKED_HUMAN
findings.199.stop_state=BLOCKED_HUMAN
findings.200.stop_state=BLOCKED_HUMAN
findings.201.stop_state=BLOCKED_HUMAN
findings.202.stop_state=BLOCKED_HUMAN
findings.203.stop_state=BLOCKED_HUMAN
findings.204.stop_state=BLOCKED_HUMAN
findings.205.stop_state=BLOCKED_HUMAN
findings.206.stop_state=BLOCKED_HUMAN
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `9a836df4-56f4-4f19-b87e-f4b9e5897767`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
FINDINGS_COUNT=1116
STOP_STATE_COUNTS:
BLOCKED_HUMAN=523
UNKNOWN=1
UNKNOWN_PENDING=592
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `7b38df63-e410-4cee-8871-6f7873ada882`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
jq: error (at evidence_store/operator_reports/blake3_8edaa909d09140eea25f4944a47c499c8b0ab177dd8570c143c9d0c9aaf4bb86.json:1): null (null) has no keys
(5)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `3576becf-454f-4728-810b-fc3551999b08`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/blake3_8edaa909d09140eea25f4944a47c499c8b0ab177dd8570c143c9d0c9aaf4bb86.json" && \
echo "TOP-LEVEL KEYS:" && jq 'keys' "$F" && \
echo "FINDINGS TYPE:" && jq -r '.findings | type' "$F"
TOP-LEVEL KEYS:
[
  "applied",
  "approval_record_id",
  "blockers",
  "created_utc",
  "errors",
  "plan_hash",
  "plan_id",
  "report_id",
  "report_type",
  "schema_version",
  "skipped",
  "status",
  "stop_state"
]
FINDINGS TYPE:
null
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/blake3_8edaa909d09140eea25f4944a47c499c8b0ab177dd8570c143c9d0c9aaf4bb86.json" && \
jq -r '
  paths(scalars)
  | select(.[-1] == "authoritative_refs")
  | @json
' "$F"
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `023beac4-947e-4c45-9097-b9c3c3644237`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
find evidence_store -type f -name '*.json' -print0 \
| xargs -0 -n 50 sh -c '
  for f in "$@"; do
    if jq -e "has(\"findings\")" "$f" >/dev/null 2>&1; then
      echo "$f"
    fi
  done
' sh \
| head -n 20
evidence_store/operator_reports/dr_24d2ec9ad19da6d49b387e461bee487f1ca72084d325c4c22244b40524a3d5e9.json
evidence_store/operator_reports/dr_15822978ce3a4685359c62bd04600c4e0a239ff19855d354fe92408501b24a0c.json
evidence_store/operator_reports/dr_8df769006bdbba5323ae2dd838a2a8ad63ab17bcd32e0be014a39cc032231867.json
evidence_store/operator_reports/dr_8ca22c2e4bcb6c0fb2b28f7c80d9cbd4b90cd7b6b2af42b2a73fc192a1b734f8.json
evidence_store/operator_reports/dr_937db5770a7c8e7dbe47363fbcd707b6df17877873ecbd1198e1654a009d642f.json
evidence_store/operator_reports/dr_472c3491474004d780e8c60d1175a4ea555416aa99c50275a0ac863c52bf2b79.json
evidence_store/operator_reports/dr_9a2f3cf3aea0c8bbc7fc6ced71456c004a1ed780ee0356bac3202f2e339f2f02.json
evidence_store/operator_reports/dr_a31c3d8fcbcf42393761ab01cae28066464dc987f706c6314e3401d9f493ef1f.json
evidence_store/operator_reports/dr_6d05b7d545e0edf3a95af79a74a646e63bd606a0479b8dcdcda8eb6c507d62cf.json
evidence_store/operator_reports/dr_af6bbe55de349e464bf66f362fac6326573ad8d5a4e8030e33dc81799c1e863c.json
evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json
evidence_store/operator_reports/dr_e3717a3956c00526897226cc87b28ec3e95f0d22ef8c107c20fa7c00315c20d3.json


---

## Source user message `25b7935c-3403-4202-80d6-ffb97d810b80`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
F=evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `fe41509f-092c-43ba-b6d8-c59956093adf`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq -r '
  "findings_type=" + (.findings|type),
  "findings_len=" + ((.findings|length) | tostring)
' "$F"
findings_type=array
findings_len=1116
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq -r '
  .findings
  | to_entries[]
  | {idx: .key, n: ((.value.authoritative_refs // []) | length)}
  | "finding[\(.idx)] refs=\(.n)"
' "$F" | head -n 50
finding[0] refs=1
finding[1] refs=1
finding[2] refs=1
finding[3] refs=1
finding[4] refs=1
finding[5] refs=1
finding[6] refs=1
finding[7] refs=1
finding[8] refs=1
finding[9] refs=1
finding[10] refs=1
finding[11] refs=1
finding[12] refs=1
finding[13] refs=1
finding[14] refs=1
finding[15] refs=1
finding[16] refs=1
finding[17] refs=1
finding[18] refs=1
finding[19] refs=1
finding[20] refs=1
finding[21] refs=1
finding[22] refs=1
finding[23] refs=1
finding[24] refs=1
finding[25] refs=1
finding[26] refs=1
finding[27] refs=1
finding[28] refs=1
finding[29] refs=1
finding[30] refs=1
finding[31] refs=1
finding[32] refs=1
finding[33] refs=1
finding[34] refs=1
finding[35] refs=1
finding[36] refs=1
finding[37] refs=1
finding[38] refs=1
finding[39] refs=1
finding[40] refs=1
finding[41] refs=1
finding[42] refs=1
finding[43] refs=1
finding[44] refs=1
finding[45] refs=1
finding[46] refs=1
finding[47] refs=1
finding[48] refs=1
finding[49] refs=1
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c67d0865-9787-4f6d-bbf4-a81752ee45b8`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
REFCOUNT HISTOGRAM:
1       523
2       113
3       88
4       70
5       68
6       53
7       41
8       34
9       23
10      22
11      21
12      17
13      2
14      5
15      7
16      2
18      2
27      1
30      2
31      1
33      1
34      1
35      1
50      1
52      1
56      2
57      2
64      1
67      1
79      1
80      1
85      1
94      1
102     1
105     1
110     1
113     1
217     1
4809    1
---- NON-1 REF FINDINGS (idx refs) ----
523     12
524     6
525     12
526     8
527     11
528     7
529     11
530     12
531     5
532     12
533     5
534     5
535     11
536     4
537     12
538     4
539     9
540     6
541     10
542     15
543     6
544     5
545     10
546     4
547     7
548     10
549     15
550     2
551     8
552     14
553     5
554     3
555     9
556     8
557     6
558     5
559     12
560     6
561     8
562     9
563     4
564     11
565     6
566     2
567     7
568     7
569     2
570     7
571     7
572     3
573     7
574     12
575     2
576     4
577     9
578     10
579     12
580     3
581     9
582     7
583     9
584     7
585     5
586     6
587     12
588     2
589     8
590     3
591     8
592     5
593     11
594     12
595     6
596     5
597     2
598     8
599     15
600     7
601     7
602     8
603     9
604     8
605     5
606     10
607     2
608     6
609     7
610     13
611     2
612     7
613     6
614     5
615     7
616     9
617     9
618     12
619     6
620     7
621     6
622     8
623     7
624     4
625     4
626     4
627     11
628     11
629     5
630     9
631     10
632     9
633     8
634     11
635     2
636     2
637     4
638     3
639     11
640     5
641     9
642     8
643     6
644     2
645     7
646     2
647     5
648     9
649     4
650     6
651     4
652     6
653     4
654     9
655     3
656     3
657     2
658     4
659     5
660     5
661     7
662     12
663     18
664     11
665     10
666     8
667     7
668     7
669     12
670     9
671     6
672     5
673     3
674     5
675     4
676     2
677     8
678     11
679     6
680     5
681     9
(deck@steamdeck aletheia-forensis)$ |

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `3d512dad-d8f7-4d86-b15d-95454ef65f8b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
ref=blake3:006757b7d4a852cecde336cb058387de9a2bf6070d055471a4fc4d8462e8e084 count=3 idxs=[506,699,1115]
ref=blake3:00f84a35138dbc9661a36862d3d18bf4e51b9b8e1cddda88224047cbb002576b count=3 idxs=[147,627,1115]
ref=blake3:011c2c35df6220a986b35e41bf413830f5276d20f504cb2c7b3aecd11cacdec5 count=3 idxs=[255,639,1115]
ref=blake3:01f53a5a92e322b3cf7108f75bbecb5633a2bb44aee0fc17143def282a41f601 count=3 idxs=[286,531,1115]
ref=blake3:029d89868b222abd9ff646f4575f088ce947b7471660c455312afb778e025425 count=3 idxs=[302,745,1115]
ref=blake3:04469945400add3dc8e08e450bcdf101d36d5d7a5c0a90e6b56a77c53ecc4cdc count=3 idxs=[170,733,1115]
ref=blake3:046b8c1d8d0bef3c6aca7a971b8b4fbac66a0a0d8c6432a6b92030a6cdbf8e52 count=3 idxs=[63,698,1115]
ref=blake3:048f976877d96886a91550c48a82ad17302bc855ef223ff29139d3fd101f90e2 count=3 idxs=[374,752,1115]
ref=blake3:0632573e2fa9ef951033f6732ce5a79dd53cb7248b284d6dcc163d430c58ef5a count=3 idxs=[242,562,1115]
ref=blake3:065995baa462b97879ea52b82826affbb16f52c5ed0de9cb83006f93b130178d count=3 idxs=[488,749,1115]
ref=blake3:08b77bef9573f6a5d42ee7c30300c7a8f745aba263a4d11de203a0191a55f9ac count=3 idxs=[69,663,1115]
ref=blake3:08bb1666a91530580d93af54ee08341554b2ffa9d3b5461c00e6c0481c170bb4 count=3 idxs=[401,545,1115]
ref=blake3:08db63a15dbdccead3f35e6e88c982303d5e90e54964142c02f1ebff28fb8b4b count=3 idxs=[134,628,1115]
ref=blake3:08ff8f11535bfa8ee785d1abca1a0dc73b632ff97a9aaf44461d9cc5266d311c count=3 idxs=[515,778,1115]
ref=blake3:0a9ab423cece0d081e0fe72a24bb565ee6f1469ca8694707d578753e59805208 count=3 idxs=[118,526,1115]
ref=blake3:0abfbf4e4fc9ff02adbaf7e445df452b6b5e326d56f5d5dc1eeb4905062cd2e4 count=3 idxs=[484,587,1115]
ref=blake3:0ad685b56a6912ab31fa51380d3485ce31c74cfb9a3f87739aaa846895f587c8 count=3 idxs=[11,770,1115]
ref=blake3:0b4a0482fa10b971e92abc0f62cb6304b4fbcccff59f26aa3a6e9b453f58b5b1 count=3 idxs=[340,1007,1115]
ref=blake3:0c6f2d05ce98ff21fce50defe76f67d96a98c0783341e6aacbf87cd5d6ee9491 count=3 idxs=[428,603,1115]
ref=blake3:0cc04f23136fe49722c0538d35c0b03fb27382455484e484d05696e72c6ad227 count=3 idxs=[22,720,1115]
ref=blake3:0dae283b99ad4117ae17c3acde602a79bde4af03e18fe5b238c1e5562489a3cf count=3 idxs=[510,662,1115]
ref=blake3:0e0656ec5cdb6144efbd0fdc94b809884abeb70fb4a80f28204f189c73305466 count=3 idxs=[176,548,1115]
ref=blake3:0e32433550175dbc7b0884415dcb406d33473529412425b7d3a831be7d27cfcd count=3 idxs=[419,725,1115]
ref=blake3:0f3ce614ac8b655fed16716b6b8bc3dd9074690fd7f1bd7d4852969dce7178b7 count=3 idxs=[417,731,1115]
ref=blake3:0f84ccacdec1f6e0e66f1a91d6950d3c41cd647f513e268d2007fc86b37b6a7a count=3 idxs=[396,549,1115]
ref=blake3:0fd9d6e2f658c2693aabbad849695e661763eba9df2bb1cebbdf095ad74e203d count=3 idxs=[308,642,1115]
ref=blake3:10cd817d8122baf0f9dcf7e8c33c471ecb500b552cd213ead75eb4f615abd529 count=3 idxs=[156,701,1115]
ref=blake3:116f42ee2f3efc53012ec6ae3ecf5d3e7d51a42c1a02424f3cf72e633f6e27a2 count=3 idxs=[479,730,1115]
ref=blake3:1180e7d78fa63ae15e6e6a7dbf5574bb79cf0983a1723ad2838fc06fe94419af count=3 idxs=[295,634,1115]
ref=blake3:1183b4ba268e0bb5dc27caee224adb24592dbd54537b9506903dd361f66e0beb count=3 idxs=[89,745,1115]
ref=blake3:11985566a06d859725490ee7470bf770fe19ec51b662f7edc50fa4f6c51612fd count=3 idxs=[390,627,1115]
ref=blake3:11a43a4fd995482b6aee9fca7e21f20cbe8599cd2293b3e377ffed4c0d54e749 count=3 idxs=[166,556,1115]
ref=blake3:11fde11efd0f49b04acb60573d30c30a3acec598ba93e62688d5f40c8ad598c4 count=3 idxs=[425,681,1115]
ref=blake3:13c233693c0d6b515022948de5781f3498e92811584d8671c845aacc904251f6 count=3 idxs=[489,837,1115]
ref=blake3:148c380f2aeeb4362377d49b87f31ded2e3ba5747d9c68e2100849dfc7ff19a5 count=3 idxs=[413,560,1115]
ref=blake3:149af564e4c78cfeca54d8d9eae43deef16d783b8ced799c9852c194a08313a0 count=3 idxs=[213,768,1115]
ref=blake3:15c85f421cb2e70ff7f06d41cccff55558a94b7daf2f3c79a0354a68ba691fa3 count=3 idxs=[309,576,1115]
ref=blake3:15fb9f837d6f4df2aaf05b4c4812a28bdc38c51e9d23587b1885aebc3a67c285 count=3 idxs=[491,863,1115]
ref=blake3:1741f352caa54db1d2f111496e1bce57dfe5c0e3683634ee00ef85869f15fd48 count=3 idxs=[110,605,1115]
ref=blake3:1786272a15935411c8c0c503eb273e6f27702eb020af9af77ff1ba0f82bb9735 count=3 idxs=[58,665,1115]
ref=blake3:17a3492796910c868425e53ea851b2ffd9b47e3db3bd4c9d0066a8a9799dfb2f count=3 idxs=[151,699,1115]
ref=blake3:17c092c8694f1daa01f6cab63e79bb785cb165bad49eb45ee20ac679a1d9131a count=3 idxs=[287,644,1115]
ref=blake3:19148dd4ac65d989955556862697aee44b41cab10be27fb8b13d5ffb5a73dd31 count=3 idxs=[19,751,1115]
ref=blake3:192e9348f7839139fc5d1ebac5ea921ba654e8c1be23e64419898f4e8aae3665 count=3 idxs=[504,563,1115]
ref=blake3:19579c16e754a19480aa2b10198c6a6854c9c4efcf2c6e51d87820e1c8bcd550 count=3 idxs=[260,667,1115]
ref=blake3:1a1ff490c19d1b6f03c4a1e274d63edcaf86b4335a856fefa2991169d4de99b6 count=3 idxs=[388,638,1115]
ref=blake3:1b8590e65f2136b9f41c195b96fb2e867a2961b959d9ce850633be0c67fd09e4 count=3 idxs=[65,705,1115]
ref=blake3:1c0248105e09f842024f74c68fb3909d3f62ebc94382657bd3e7235411e24b87 count=3 idxs=[248,799,1115]
ref=blake3:1f411328085bab94c548fc6d0c89da5a8f84abdfbe9c26d2e033d0ea702a74a5 count=3 idxs=[149,804,1115]
ref=blake3:1fd2538ac71e93bdcb2a3f0308369b446b546bbfbfe6643d2b9144f302826bab count=3 idxs=[423,962,1115]
(deck@steamdeck aletheia-forensis)$ 

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
jq: error (at evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json:1): Cannot index number with string "key"
(5)(deck@steamdeck aletheia-forensis)$ jq '.findings[IDX] | {title, kind, severity, message, authoritative_refs_len: ((.authoritative_refs//[])|length)}' "$F"
jq: error: IDX/0 is not defined at <top-level>, line 1, column 11:
    .findings[IDX] | {title, kind, severity, message, authoritative_refs_len: ((.authoritative_refs//[])|length)}
              ^^^
jq: 1 compile error
(3)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `b0b037b9-0134-4b3c-abf7-472fa692938b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
idx=1115        refs=4809
idx=929 refs=217
idx=961 refs=113
idx=934 refs=110
idx=944 refs=105
idx=945 refs=102
idx=947 refs=94
idx=1007        refs=85
idx=962 refs=80
idx=967 refs=79
idx=949 refs=67
idx=1010        refs=64
idx=932 refs=57
idx=963 refs=57
idx=924 refs=56
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
{
  "idx": 1115,
  "kind": null,
  "severity": "WARNING",
  "title": null,
  "message": null,
  "authoritative_refs_len": 4809
}
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
{"len":4809,"head":["blake3:000118996d1272d4e31f3cc8f2272ba1ab260af5a45db9d7137c3b31d94eaed7","blake3:0001c29e3f8ea71c95ab31e8af8a72817e8ee8272044cd5cebaf6d0a9d94a233","blake3:000cb4f9b709ff1f8bcf594b015b5d0b6cce7d520449a93341b2d78ea7339a83","blake3:00157417bdde7def4385e833df1b87b4944f1ba36444e2f865c9d450027f3b2d","blake3:0018a2079a7c76c5bedf60c4801feab00c33e0db0fec10955f83cb4018ea46e0","blake3:0025dec5efc7b3f78d95cd59fe591fb5c3e34345c2c8bfd1e4a8f5c4729177d7","blake3:002a28840a8f7c2b39b61137074d256ad8d7b9d2036b549b0a7c223218cbb07b","blake3:003484d1c29ab569d2056da80504f8389430989874c37e4d12038a4e9832f831","blake3:004560feab17ed6ad7825900c2240f0dee34045af6d64f275c28e011d924fd26","blake3:0048e46eaddb03491257e201756611e650d4eb8b95254a72ba86e28600783936"],"tail":["blake3:ff65cf383df02826ab32bf88dae1fe0a5b1fe944a21bba7d22db3e0a37cb7830","blake3:ff6f64dbe7b43b51140e46bb6e1a566539e713bed347ecce2c51d3d8a80f250d","blake3:ff8e070c649ba5d09612977eb12877082d00db68b21dc4698a57601c3b6855ad","blake3:ffa705e6ddd216a2596bcaefbd5b2afa8455138c3e1af3d2e3c8c1a2cfaf8e23","blake3:ffa73b2312b38413ca5a93f55e8b7ebc6a8b4e6054e7b5e2563b1430bde33a77","blake3:ffb1981bfa09d5ff934ae6217f3545a2f1d89979ed834937a33f1ab9d0e9a3ac","blake3:ffd30777cb8f774f1ad29bff3bacd4206acc583e590be6837d17dfb213f5301b","blake3:ffd441b0e18f937223b6de2c86dd87f6d2b15c6e59974b9a3bed57e09ec37d45","blake3:ffdf6369b91699f87dcb8c5372627a6ebf6e0b0e074e2849e019e741a1050d43","blake3:ffe0e3fbf011007853a052746ba691e21ebb409d033401df013a161d117713db"]}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `cf0d0bfc-02db-4f9e-92c0-db8e80cfa9e8`

(2)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

FILE="$(ls -t evidence_store/operator_reports/dr_*.json | head -n 1)"

echo "FILE=$FILE"

jq -r '.doctor_report_id, .status, .stop_state' "$FILE"
FILE=evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json
dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e
null
null
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `919f22ba-fe45-4fac-8bdf-f1facd4fa6fb`

(deck@steamdeck aletheia-forensis)$ jq -r '.evidence_snapshot_id, .policy_snapshot_id' "$FILE"
blake3:9508aea26d0f15d7a233045a15e44eecff85c97fe4f2d560e92e18f26bde4e2c
blake3:f1c7d92ea2bed9a4c4a3e36d62786a459a86b381c89cf596c7815998b8bbf4bf
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `292a8e58-3d67-43a8-9680-8b87207473ea`

(deck@steamdeck aletheia-forensis)$ FILE="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json"

jq -r '.findings[].authoritative_refs[]?' "$FILE" \
  | sort \
  | uniq -c \
  | awk '$1>1' \
  | head -n 20
      2 blake3:000118996d1272d4e31f3cc8f2272ba1ab260af5a45db9d7137c3b31d94eaed7
      2 blake3:0001c29e3f8ea71c95ab31e8af8a72817e8ee8272044cd5cebaf6d0a9d94a233
      2 blake3:000cb4f9b709ff1f8bcf594b015b5d0b6cce7d520449a93341b2d78ea7339a83
      2 blake3:00157417bdde7def4385e833df1b87b4944f1ba36444e2f865c9d450027f3b2d
      2 blake3:0018a2079a7c76c5bedf60c4801feab00c33e0db0fec10955f83cb4018ea46e0
      2 blake3:0025dec5efc7b3f78d95cd59fe591fb5c3e34345c2c8bfd1e4a8f5c4729177d7
      2 blake3:002a28840a8f7c2b39b61137074d256ad8d7b9d2036b549b0a7c223218cbb07b
      2 blake3:003484d1c29ab569d2056da80504f8389430989874c37e4d12038a4e9832f831
      2 blake3:004560feab17ed6ad7825900c2240f0dee34045af6d64f275c28e011d924fd26
      2 blake3:0048e46eaddb03491257e201756611e650d4eb8b95254a72ba86e28600783936
      3 blake3:006757b7d4a852cecde336cb058387de9a2bf6070d055471a4fc4d8462e8e084
      2 blake3:006d3024f4f4bf38c283f2079960a150fa88dcc1c81613fdbac1d7cc4b8e5e4b
      2 blake3:0075441bc9dcfd8f73063fda282bf564967b8fe935e107f853ea42863954fbb2
      2 blake3:00772b29a929694bd5a7a750ff4dce0487b5bacfec6e2db6d444301381a02aa7
      2 blake3:007778f0f59f8a1000ae75e2e9d40ea49cdd394963ece68e685e391f1c51e293
      2 blake3:0088e3caa4aa4954cdfaee571c476f44c5cfc8f83d8bfca879452d29ca29dab6
      2 blake3:009094049f60a012aebc218ae3f6ce87959cce31ff6205d0ed9d724f725e1ab7
      2 blake3:00aad32d950e3cabbf4a60a0e6949972d39c8d64e4fcd1b722a41173e8a88054
      2 blake3:00acd77f045984f790e90ec6a896b466fd1ea734b0a69cf5d5accc657a12caa7
      2 blake3:00c13c1b809a172999a4dfa831942e6ebc950e8838213e50e0ad77a5cc8e4554
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f732b530-4f69-4e35-97d5-34b71d717c8d`

(deck@steamdeck aletheia-forensis)$ FILE="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json"

jq -r '
  (.findings[1115].authoritative_refs // []) as $big
  | (.findings[1018].authoritative_refs // [])
  | map(select(. as $r | $big | index($r)))
  | length
' "$FILE"
56
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `06ef690d-6a3f-4e50-a212-d12a64dee78a`

(deck@steamdeck aletheia-forensis)$ FILE="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json"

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
ov=56
n1018=56
n1115=4809
ov/n1018=1
ov/n1115=0.011644832605531296
(deck@steamdeck aletheia-forensis)$ 

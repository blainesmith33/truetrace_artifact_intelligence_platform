# Usability failures and requirements for structured reports

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9p. AI Operator _ Library Doctor_698e5ff7-6b8c-8332-ba37-5df3b49ac3a8.raw.json` (blob `6f1505932ff9bb5d91cad36396edcb12f3d2840e`); Markdown blob `78e81b3cf500d153f509ce1a380f464b56314448`. Historical evidence only, not new authorization or runtime certification.

## Source user message `b887d358-5d2f-4404-ba22-db6c17cc0915`

thank you for the update.

this is making Konsole crash

---

## Source user message `45a94b41-eb8f-4b16-b8b6-ce860ed5eedf`

still crashing

---

## Source user message `b82eb9c9-0ba4-465b-8802-047314e28635`

(deck@steamdeck aletheia-forensis)$ # suspects.txt = the pasted output (one item per line)
perl -ne '
  if (/duration_cluster:n=(\d+)/) {
    $n=$1; print "$n\t$_";
  }
' suspects.txt | sort -n | head -n 50
Can't open suspects.txt: No such file or directory.
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `7f60d14b-b780-4f57-b72c-25e7271de34c`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq -r '.findings[] | select(.finding_type=="EPISODIC_RUNTIME_CANDIDATE") | .debug_line' \
evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json \
> suspects.txt
(deck@steamdeck aletheia-forensis)$ perl -ne '
  if (/duration_cluster:n=(\d+)/) {
    $n=$1; print "$n\t$_";
  }
' suspects.txt | sort -n | head -n 50
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `80703fee-7590-4b89-a0f9-638d9fc328de`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
echo "=== suspects.txt lines ===" && wc -l suspects.txt && \
echo "=== first 20 lines ===" && sed -n '1,20p' suspects.txt && \
echo "=== any duration_cluster? ===" && rg -n 'duration_cluster' suspects.txt || true && \
echo "=== any duration_cluster:n=### ? ===" && rg -n 'duration_cluster:n=' suspects.txt || true
=== suspects.txt lines ===
0 suspects.txt
=== first 20 lines ===
=== any duration_cluster? ===
=== any duration_cluster:n=### ? ===
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `3ccfac4e-df48-4935-88f1-c6ba94394527`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && jq -r '  "=== top-level keys ===",                                                                                           (keys_unsorted | @json),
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
=== top-level keys ===
["determinism","doctor_report_id","evidence_snapshot_id","findings","inputs","operator_scope","policy_snapshot_id","schema_id","schema_version","toolchain_manifest_id"]

=== findings count (if present) ===
1116

=== finding_type histogram (if findings present) ===
MISSING_finding_type    1116

=== first finding (if present) ===
{"authoritative_refs":["blake3:425d54c1b9efe7fdc83b46a73b9796c229c00a9f1a416238a891945ae6bd28c2"],"explanation":"Same file_hash detected at multiple paths.\nfile_hash: blake3:0096dc9e9f264284e5a137c4c4464edd86aba4bd1e2a8dd202a8e1e37d775e55\npaths:\n - /run/media/deck/20_TB/media_library/movies/Beaver, The (2011)/Beaver, The (2011).avi\n - /run/media/deck/20_TB/media_library/movies/Beaver_The_2011_PG-13 (1)/Beaver, The (2011).avi\n - /run/media/deck/20_TB/media_library/movies/Beaver_The_2011_PG-13 (3)/Beaver, The (2011).avi\n - /run/media/deck/20_TB/media_library/movies/Beaver_The_2011_PG-13/Beaver, The (2011).avi","finding_code":"DUPLICATE_CONTENT","recommended_action":"REVIEW_DUPLICATES","severity":"ACTIONABLE","stop_state":"BLOCKED_HUMAN"}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `914471e4-0ad0-4d2e-ab28-67a7061d9f02`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq -r '
  "=== finding_code histogram ===",
  (.findings
   | map(.finding_code // "MISSING_finding_code")
   | group_by(.)
   | map("\(.[0])\t\(length)"))[]
' evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json | sed -n '1,200p'
=== finding_code histogram ===
DUPLICATE_CONTENT       523
POSSIBLE_EPISODIC_CONTENT       1
POSSIBLE_SAME_RUNTIME   592
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `2f53c314-e519-41c4-9b18-fd8969c8989e`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --fixed-strings "finding_type" src/aletheia_forensis && \
echo "-----" && \
rg -n --fixed-strings "finding_code" src/aletheia_forensis
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `b03c1ff4-5b4e-440a-948e-187be0367b94`

(deck@steamdeck aletheia-forensis)$ F="PATH/TO/THE_JSON_YOU_VALIDATED.json"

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
jq: error: Could not open file PATH/TO/THE_JSON_YOU_VALIDATED.json: No such file or directory
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `db113fa2-d36b-4fdc-bf18-2900aa29e348`

(2)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
F="$(ls -t evidence_store/operator_reports/blake3_*.json | head -n 1)"
echo "F=$F"
F=evidence_store/operator_reports/blake3_8edaa909d09140eea25f4944a47c499c8b0ab177dd8570c143c9d0c9aaf4bb86.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `8dfd695e-9944-4e58-9008-7aff7ba61020`

I'm not sure what you're even asking me to do

---

## Source user message `c88328fb-58a1-4df3-a5cd-5c0e3009a77f`

(deck@steamdeck aletheia-forensis)$ awk '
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
awk: fatal: cannot open file `clusters.txt' for reading: No such file or directory
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c04430cc-a65e-44f6-bd57-52650c059869`

(deck@steamdeck aletheia-forensis)$ wc -l clusters.txt
0 clusters.txt
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `36afa830-e881-4b71-b19a-047f1f0668a8`

that last one crashes konsole

---

## Source user message `492d9bed-0835-4f25-874b-7a61761e4fef`

(deck@steamdeck aletheia-forensis)$ FILE="evidence_store/operator_reports/<that_report>.json"

jq '.artifacts | length' "$FILE"
jq -r '.status, .stop_state' "$FILE"
jq: error: Could not open file evidence_store/operator_reports/<that_report>.json: No such file or directory
jq: error: Could not open file evidence_store/operator_reports/<that_report>.json: No such file or directory
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `3a0c2a78-a905-4cee-8885-5b710045342c`

this was intended for my konsole

---

## Source user message `88fd30d1-3743-4f5b-8b95-2865329f5624`

(deck@steamdeck aletheia-forensis)$ FILE="PATH/TO/that.json"

jq -r '.[].artifact_id' "$FILE" \
  | sort \
  | uniq -c \
  | awk '$1>1'
jq: error: Could not open file PATH/TO/that.json: No such file or directory
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c29302aa-0064-48bd-b524-4e719fa28a1a`

wtf. you keep asking me to pull something out of that cluster of shit? not thanks. 

---

## Source user message `03e6c6a5-5edc-44d3-8d60-cf1f759ae790`

that prints off the screen

# Actual EvidenceObject and cross-finding reference overlap

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9p. AI Operator _ Library Doctor_698e5ff7-6b8c-8332-ba37-5df3b49ac3a8.raw.json` (blob `6f1505932ff9bb5d91cad36396edcb12f3d2840e`); Markdown blob `78e81b3cf500d153f509ce1a380f464b56314448`. Historical evidence only, not new authorization or runtime certification.

## Source user message `02c18b0a-8565-4b64-a70e-aaa14a315204`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
EID="blake3:e6915e4d3349f78d7bf7bf8c97d93282fa929e9b16eb5801626b08a8ddb11eaa" && \
F="$(grep -RIl "\"$EID\"" evidence_store/objects/blake3 | head -n 1)" && \
echo "EVIDENCE_OBJECT_FILE=$F" && \
jq . "$F"
EVIDENCE_OBJECT_FILE=evidence_store/objects/blake3/bl/blake3:e6915e4d3349f78d7bf7bf8c97d93282fa929e9b16eb5801626b08a8ddb11eaa.json
{
  "evidence_object_id": "blake3:e6915e4d3349f78d7bf7bf8c97d93282fa929e9b16eb5801626b08a8ddb11eaa",
  "evidence_snapshot_id": "blake3:9508aea26d0f15d7a233045a15e44eecff85c97fe4f2d560e92e18f26bde4e2c",
  "extractor_binary_hash": "blake3:0000000000000000000000000000000000000000000000000000000000000000",
  "extractor_config_hash": "blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c",
  "file_hash": "blake3:552ccac01cff936593697d6dd6ff085be8faaedf7bf41d6e5b91c76347ccda42",
  "file_size": 365248754,
  "object_type": "EvidenceObject",
  "policy_snapshot_id": "blake3:f1c7d92ea2bed9a4c4a3e36d62786a459a86b381c89cf596c7815998b8bbf4bf",
  "schema_version": "1.0"
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `6aa605cb-4895-4101-8dbd-d843d38a0e32`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
EID="blake3:e6915e4d3349f78d7bf7bf8c97d93282fa929e9b16eb5801626b08a8ddb11eaa" && \
jq -r --arg id "$EID" '
  .findings
  | to_entries[]
  | select((.value.authoritative_refs // []) | index($id))
  | "finding[\(.key)] severity=\(.value.severity) code=\(.value.finding_code)"
' "$F"
finding[1018] severity=WARNING code=POSSIBLE_SAME_RUNTIME
finding[1115] severity=WARNING code=POSSIBLE_EPISODIC_CONTENT
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `6f31e408-b7a1-420b-b0ed-207cbf1c799d`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq '
  .findings["1018"],
  .findings["1115"]
' "$F"
jq: error (at evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json:1): Cannot index array with string "1018"
(5)(deck@steamdeck aletheia-forensis)$ 

---

## Source assistant message `c3954e57-98ef-4f65-a4e3-b857c004e650`

`.findings` is an **array**, not an object keyed by `"1018"`. So you need to select by `finding_id` (or by array index if that’s what “finding[1018]” was *printing*, which is ambiguous).

Do this in two shots:

### 1) Confirm the selector fields on those two findings
```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq -r '
  .findings[]
  | select(.finding_code=="POSSIBLE_SAME_RUNTIME" or .finding_code=="POSSIBLE_EPISODIC_CONTENT")
  | "id=\(.finding_id // "NA") idx=\(.finding_index // "NA") code=\(.finding_code) severity=\(.severity)"
' "$F"
```

### 2) Dump the full JSON for just those two findings
```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
F="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json" && \
jq '
  .findings[]
  | select(.finding_code=="POSSIBLE_SAME_RUNTIME" or .finding_code=="POSSIBLE_EPISODIC_CONTENT")
' "$F"
```

If step (1) prints neither `finding_id` nor `finding_index`, paste the first ~30 lines of one of those finding objects and I’ll give you the exact jq filter that matches the report’s schema.

---

## Source assistant message `b032e35c-f06c-4ae9-851f-ad6df78dabe7`

That’s definitive:

- `n1018=56`
- `ov=56`
- `ov/n1018=1`  → **finding[1018].authoritative_refs is a strict subset of finding[1115]** (in fact identical to the overlap)
- `n1115=4809` and `ov/n1115≈0.0116` → it’s a **tiny slice** of the big bucket

So 1115 is basically a *giant catch-all* set, and 1018 is one specific “view” entirely contained inside it.

### What this means (operationally)
You are getting **redundant reporting** in the sense that 1018 doesn’t contribute *any new authoritative refs* beyond 1115—its only value is **explanation/segmentation** (“these 56 are the same-runtime subset inside the episode-scale pool”).

### If you want to locate the cause quickly
Identify what finding 1115 *is* (its `action_type`, `finding_type`, `reason`, etc.) and confirm it’s the “episode candidate pool” or similarly broad net, then ensure downstream presentation either:

1) **suppresses subset findings** when a superset finding is already present, *or*  
2) **renders subset findings as children** of the superset finding (so it’s not perceived as duplicate).

Minimal next command to inspect the two records side-by-side:

```bash
FILE="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json"
jq '
  {i:1018, f:.findings[1018]},
  {i:1115, f:.findings[1115]}
' "$FILE"
```

If you paste the relevant fields from those two findings (or that jq output), I can tell you which of the two is mis-modeled (too broad), and what the correct containment/rendering rule should be.

---

## Source user message `e15a1403-84fd-402f-9a9f-8d3f849b416b`

I can tell you already, this should not be one  big fucking  cluster fuck. this should be split at the very least, according to my folder structure. these are individual tv shows with multiple seasons for each.

---

## Source assistant message `38878e58-76f8-4c4b-a463-92b2fb94fbfa`

Correct. Then the current behavior is wrong.

If these are separate TV shows with multiple seasons, then `POSSIBLE_EPISODIC_CONTENT` should be partitioned at minimum by show identity — not emitted as one global 4,809-item super-cluster.

Right now the heuristic is behaving like:

> “All episodic-looking runtimes across the entire snapshot → single bucket.”

That ignores identity boundaries.

We need to confirm whether the giant bucket spans multiple show directories.

Run exactly this:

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

What this does:
- Extracts the episodic mega-bucket
- Maps refs → evidence objects
- Pulls their paths
- Collapses to top-level show directory
- Counts how many distinct shows are inside

If you see many different show names in the output, then the heuristic is clearly crossing identity boundaries and must be refactored.

Stop after running it and paste the output.

---

## Source user message `9974dd14-db5c-4cb7-af11-9ac379191614`

(deck@steamdeck aletheia-forensis)$ FILE="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json"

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
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `d2d0fc5a-d71f-4acd-8475-3228de964979`

(deck@steamdeck aletheia-forensis)$ FILE="evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json"

jq -r '
  .findings[]
  | select((.finding_code // .code // .id // "") | tostring | contains("EPISOD"))
  | {finding_code:(.finding_code // .code // .id), keys:(keys|sort), sample: .}
' "$FILE" | head -n 80
{
  "finding_code": "POSSIBLE_EPISODIC_CONTENT",
  "keys": [
    "authoritative_refs",
    "explanation",
    "finding_code",
    "recommended_action",
    "severity",
    "stop_state"
  ],
  "sample": {
    "authoritative_refs": [
      "blake3:000118996d1272d4e31f3cc8f2272ba1ab260af5a45db9d7137c3b31d94eaed7",
      "blake3:0001c29e3f8ea71c95ab31e8af8a72817e8ee8272044cd5cebaf6d0a9d94a233",
      "blake3:000cb4f9b709ff1f8bcf594b015b5d0b6cce7d520449a93341b2d78ea7339a83",
      "blake3:00157417bdde7def4385e833df1b87b4944f1ba36444e2f865c9d450027f3b2d",
      "blake3:0018a2079a7c76c5bedf60c4801feab00c33e0db0fec10955f83cb4018ea46e0",
      "blake3:0025dec5efc7b3f78d95cd59fe591fb5c3e34345c2c8bfd1e4a8f5c4729177d7",
      "blake3:002a28840a8f7c2b39b61137074d256ad8d7b9d2036b549b0a7c223218cbb07b",
      "blake3:003484d1c29ab569d2056da80504f8389430989874c37e4d12038a4e9832f831",
      "blake3:004560feab17ed6ad7825900c2240f0dee34045af6d64f275c28e011d924fd26",
      "blake3:0048e46eaddb03491257e201756611e650d4eb8b95254a72ba86e28600783936",
      "blake3:006757b7d4a852cecde336cb058387de9a2bf6070d055471a4fc4d8462e8e084",
      "blake3:006d3024f4f4bf38c283f2079960a150fa88dcc1c81613fdbac1d7cc4b8e5e4b",
      "blake3:0075441bc9dcfd8f73063fda282bf564967b8fe935e107f853ea42863954fbb2",
      "blake3:00772b29a929694bd5a7a750ff4dce0487b5bacfec6e2db6d444301381a02aa7",
      "blake3:007778f0f59f8a1000ae75e2e9d40ea49cdd394963ece68e685e391f1c51e293",
      "blake3:0088e3caa4aa4954cdfaee571c476f44c5cfc8f83d8bfca879452d29ca29dab6",
      "blake3:009094049f60a012aebc218ae3f6ce87959cce31ff6205d0ed9d724f725e1ab7",
      "blake3:00aad32d950e3cabbf4a60a0e6949972d39c8d64e4fcd1b722a41173e8a88054",
      "blake3:00acd77f045984f790e90ec6a896b466fd1ea734b0a69cf5d5accc657a12caa7",
      "blake3:00c13c1b809a172999a4dfa831942e6ebc950e8838213e50e0ad77a5cc8e4554",
      "blake3:00c2354d6f3c8da00105e161f97d0b9dbe64deb3350822ec468e7ab435d2546a",
      "blake3:00c60a1bc0ad62866fd4f198a9f75c69c672b335cf3ff4d8c727e7031793f7ee",
      "blake3:00c9949f5988a6dd04bb8b041028f5059dd8249fa91bd510b591b1088a06bede",
      "blake3:00eabf00272c3e72793de455e01ac932dbfbb00333dfaf037edfc23a0b4e4afc",
      "blake3:00ebf7ad4813a67f44c3325d76ab710d71ee2e5e3ea70a8d0ea285e5649f1178",
      "blake3:00f5fe2f5d5b3b5785a40c04c9e24435b480f7ccb9d1678547ba8b498ea8c523",
      "blake3:00f84a35138dbc9661a36862d3d18bf4e51b9b8e1cddda88224047cbb002576b",
      "blake3:01059b8ea7683cf53793641c53b917ef5555dd97ecbce449a586f35207f842ce",
      "blake3:01096da828689824d6f4e71b9642f16d5091c6bbfecc3a46ad6faf897a324e7e",
      "blake3:01198c0e5bce2373afcb24fea94fdc2cbb23b20f1bf74e26ec7e40baa619754d",
      "blake3:011c2c35df6220a986b35e41bf413830f5276d20f504cb2c7b3aecd11cacdec5",
      "blake3:01238bf4bacc988f273f28396610dec03b94f6395883d2aba419fa5ab7488aa9",
      "blake3:01295272ae31fbdb9f84f38cf8731a58ad627ddf4c4c5d95dcda0242d5d2ece1",
      "blake3:012b17941de0c6167d2bfb7f23c942cfa9aaf724662b84936e741b299a1a2a1a",
      "blake3:013f03f9c5c293e57c14b1749c55d1196a234f671789eebad17c172c5cdf58ef",
      "blake3:015c2bd6fb9f65499940bdea7bc62307babe996de8d7c01112ea4ac37caee49b",
      "blake3:016018742d6c805416ad9014c4344c28bd08fb0816d4478568ab7c81de2b5236",
      "blake3:018ad6bc51e42c6646c9281e0b58bdf9b1aa732b45cdf27396bdcc2fdcfd5c8d",
      "blake3:019fd6520fe14f7f8cc819c8f98814e569b343a33fc7fd5ce3f268386e08869d",
      "blake3:01b536d2dc3be4b0c5930f7ebce376fdfa1063a50a8b93987d76989b92b44841",
      "blake3:01c3615eaf09d108085ea30c4e06b3c25fb55698e749617e920602361ba0c0c0",
      "blake3:01ccaeb44f405939e2526612ba5ade378881dde53b19ff8c9159fb6b77342b3c",
      "blake3:01edfb033d7696c74ab05d318ccb3dc8ef8f8a6f498b35d46f66647553d1ff3f",
      "blake3:01f53a5a92e322b3cf7108f75bbecb5633a2bb44aee0fc17143def282a41f601",
      "blake3:01f88dca5c3b173c4d3e4b38b53eeedb521401369a339fe25ff9b48b7e845fa3",
      "blake3:01fb750d9abd5115cc30acc0775c9d2902e6143694d8d0e09805a615f239920f",
      "blake3:0204a759984fa7016b4e185876ef9e5250e517b296fab3a8d44873d858534076",
      "blake3:02075aabd5649370cf5ecf3e376bf2e8bffa1fd46bcecf9257f8ad1ed0fa3975",
      "blake3:021256386bf44a11c4c7b221a5e307b6bf3bb6d5621f40b531402f9a9fd9eef8",
      "blake3:024274509dc7a05efb69af51597def8452779d21a84f4624fc60fe3f87b37e6e",
      "blake3:0243a1d6e5b62513162f75d59f7989e31a88899cf706281f22b4ab944fa1991e",
      "blake3:024b211c1fd6f696bfde08c9b157e14305c84b54549eaa9ee0f1bde80752cce1",
      "blake3:025e2fc415cea1e2c0003ac7c75cfa2989f01b5093bff8ca91f441207cead595",
      "blake3:02684c15ac86cf269f93c2bf6574cc5235bc1387a6ec95ea7dee382803021a76",
      "blake3:02788c914666fcd150c83c33523c65643e23c4cb3666cdbfea852273a25c36f1",
      "blake3:027f79731d79783bad41d1a20c12b0031e6c7ee185cac89696f5d115e6b8fff4",
      "blake3:029d89868b222abd9ff646f4575f088ce947b7471660c455312afb778e025425",
      "blake3:02b8230677f2c1ac04dd4dee376807241e961a1680328e867b8a8fcd83cf9020",
      "blake3:02c340aa9c0e282f49c9087379b58f00cafeb5b85efd3408e01c11a289064bb9",
      "blake3:02cc1872f7d255287b54c48a24f7d17913656142d5ca6287a877e428f45a41b3",
      "blake3:02ddc48ee04ad462e3a3fa0ea1154b85ed168d5bf61dccf55d310e6ce7b498e9",
      "blake3:02e025a8fbd94ad8844f34239c48b59af931d15fd302b0d8d202bcc48fba3e61",
      "blake3:02f18ce65b9474d4d5c2943b1e606fbc5e32a4889cfba69f2be23c65f42c0646",
      "blake3:031f34ee99410b1247b7c82611f7edf896b8ba713ff4ceb9e5eef34bc1bd6739",
      "blake3:032daee2b7801226ad16e0b8399d86f863e52fa05069d6fd1a7f71c7b5fa48b4",
      "blake3:033f03574dd3077ced4cd330f220b50cdf66ccfe7ee2bac3bac5126b27aa875e",
      "blake3:0340cff5675079e373a4168f6c3e0804e49783b001843f41f533a5f921828450",
      "blake3:03675d59e0738cbb9c63b6c9be69883d47bbc099c410492e3bf92f9d5fe208a4",
(deck@steamdeck aletheia-forensis)$ jq -r '
  .findings[]
  | select((.finding_code // .code // .id // "") | tostring | contains("EPISOD"))
  | .. | arrays
  | map(select(type=="string"))
  | .[]
' "$FILE" | head -n 50
blake3:000118996d1272d4e31f3cc8f2272ba1ab260af5a45db9d7137c3b31d94eaed7
blake3:0001c29e3f8ea71c95ab31e8af8a72817e8ee8272044cd5cebaf6d0a9d94a233
blake3:000cb4f9b709ff1f8bcf594b015b5d0b6cce7d520449a93341b2d78ea7339a83
blake3:00157417bdde7def4385e833df1b87b4944f1ba36444e2f865c9d450027f3b2d
blake3:0018a2079a7c76c5bedf60c4801feab00c33e0db0fec10955f83cb4018ea46e0
blake3:0025dec5efc7b3f78d95cd59fe591fb5c3e34345c2c8bfd1e4a8f5c4729177d7
blake3:002a28840a8f7c2b39b61137074d256ad8d7b9d2036b549b0a7c223218cbb07b
blake3:003484d1c29ab569d2056da80504f8389430989874c37e4d12038a4e9832f831
blake3:004560feab17ed6ad7825900c2240f0dee34045af6d64f275c28e011d924fd26
blake3:0048e46eaddb03491257e201756611e650d4eb8b95254a72ba86e28600783936
blake3:006757b7d4a852cecde336cb058387de9a2bf6070d055471a4fc4d8462e8e084
blake3:006d3024f4f4bf38c283f2079960a150fa88dcc1c81613fdbac1d7cc4b8e5e4b
blake3:0075441bc9dcfd8f73063fda282bf564967b8fe935e107f853ea42863954fbb2
blake3:00772b29a929694bd5a7a750ff4dce0487b5bacfec6e2db6d444301381a02aa7
blake3:007778f0f59f8a1000ae75e2e9d40ea49cdd394963ece68e685e391f1c51e293
blake3:0088e3caa4aa4954cdfaee571c476f44c5cfc8f83d8bfca879452d29ca29dab6
blake3:009094049f60a012aebc218ae3f6ce87959cce31ff6205d0ed9d724f725e1ab7
blake3:00aad32d950e3cabbf4a60a0e6949972d39c8d64e4fcd1b722a41173e8a88054
blake3:00acd77f045984f790e90ec6a896b466fd1ea734b0a69cf5d5accc657a12caa7
blake3:00c13c1b809a172999a4dfa831942e6ebc950e8838213e50e0ad77a5cc8e4554
blake3:00c2354d6f3c8da00105e161f97d0b9dbe64deb3350822ec468e7ab435d2546a
blake3:00c60a1bc0ad62866fd4f198a9f75c69c672b335cf3ff4d8c727e7031793f7ee
blake3:00c9949f5988a6dd04bb8b041028f5059dd8249fa91bd510b591b1088a06bede
blake3:00eabf00272c3e72793de455e01ac932dbfbb00333dfaf037edfc23a0b4e4afc
blake3:00ebf7ad4813a67f44c3325d76ab710d71ee2e5e3ea70a8d0ea285e5649f1178
blake3:00f5fe2f5d5b3b5785a40c04c9e24435b480f7ccb9d1678547ba8b498ea8c523
blake3:00f84a35138dbc9661a36862d3d18bf4e51b9b8e1cddda88224047cbb002576b
blake3:01059b8ea7683cf53793641c53b917ef5555dd97ecbce449a586f35207f842ce
blake3:01096da828689824d6f4e71b9642f16d5091c6bbfecc3a46ad6faf897a324e7e
blake3:01198c0e5bce2373afcb24fea94fdc2cbb23b20f1bf74e26ec7e40baa619754d
blake3:011c2c35df6220a986b35e41bf413830f5276d20f504cb2c7b3aecd11cacdec5
blake3:01238bf4bacc988f273f28396610dec03b94f6395883d2aba419fa5ab7488aa9
blake3:01295272ae31fbdb9f84f38cf8731a58ad627ddf4c4c5d95dcda0242d5d2ece1
blake3:012b17941de0c6167d2bfb7f23c942cfa9aaf724662b84936e741b299a1a2a1a
blake3:013f03f9c5c293e57c14b1749c55d1196a234f671789eebad17c172c5cdf58ef
blake3:015c2bd6fb9f65499940bdea7bc62307babe996de8d7c01112ea4ac37caee49b
blake3:016018742d6c805416ad9014c4344c28bd08fb0816d4478568ab7c81de2b5236
blake3:018ad6bc51e42c6646c9281e0b58bdf9b1aa732b45cdf27396bdcc2fdcfd5c8d
blake3:019fd6520fe14f7f8cc819c8f98814e569b343a33fc7fd5ce3f268386e08869d
blake3:01b536d2dc3be4b0c5930f7ebce376fdfa1063a50a8b93987d76989b92b44841
blake3:01c3615eaf09d108085ea30c4e06b3c25fb55698e749617e920602361ba0c0c0
blake3:01ccaeb44f405939e2526612ba5ade378881dde53b19ff8c9159fb6b77342b3c
blake3:01edfb033d7696c74ab05d318ccb3dc8ef8f8a6f498b35d46f66647553d1ff3f
blake3:01f53a5a92e322b3cf7108f75bbecb5633a2bb44aee0fc17143def282a41f601
blake3:01f88dca5c3b173c4d3e4b38b53eeedb521401369a339fe25ff9b48b7e845fa3
blake3:01fb750d9abd5115cc30acc0775c9d2902e6143694d8d0e09805a615f239920f
blake3:0204a759984fa7016b4e185876ef9e5250e517b296fab3a8d44873d858534076
blake3:02075aabd5649370cf5ecf3e376bf2e8bffa1fd46bcecf9257f8ad1ed0fa3975
blake3:021256386bf44a11c4c7b221a5e307b6bf3bb6d5621f40b531402f9a9fd9eef8
blake3:024274509dc7a05efb69af51597def8452779d21a84f4624fc60fe3f87b37e6e
(deck@steamdeck aletheia-forensis)$ 

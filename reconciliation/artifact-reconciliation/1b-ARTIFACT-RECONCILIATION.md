# Subsystem 1b — Artifact-Level Reconciliation Record

Source conversation: `1b. Evidence & Fingerprinting Engine` (`69793642-8adc-8326-82e6-56d4e22431c8`).

## Raw extraction results
- Raw JSON fenced payloads extracted: 217.
- Languages: 84 unspecified, 14 JSON, 68 Bash, 49 Python, 1 text, 1 INI.
- Payloads with nearby file/path references: 97.
- Candidate path references include implementation modules, schemas, tests, commands, directory trees and diagnostic snippets. A path mention is not by itself a complete file.
- Limited credential-pattern scan: zero matches in extracted fenced payload bodies.

## Standalone full-file candidates reconstructed
| Recovered file | Original path | Raw payload ordinal | Source message | Version interpretation |
|---|---|---:|---|---|
| `snapshot_store-v1.py` | `src/aletheia_forensis/policy/snapshot_store.py` | 14 | `179e7d58-850c-4fce-919d-077c8352802c` | Earlier complete replacement |
| `ids-primitives-v1.py` | `src/aletheia_forensis/ids/primitives.py` | 35 | `302b34b4-18eb-4ea3-be0e-bc28a287509b` | Complete file introduced |
| `extractor-config-v1.py` | `src/aletheia_forensis/provenance/extractor_config.py` | 74 | `4e77dcf2-75f4-4758-9628-9c4e0c0883df` | Complete file explicitly requested |
| `snapshot_store-v2.py` | `src/aletheia_forensis/policy/snapshot_store.py` | 82 | `5693ebe7-cd2f-479b-9f04-10e994aa0f2b` | Later authoritative replacement in this conversation |
| `canonical-json-v1.py` | `src/aletheia_forensis/util/canonical_json.py` | 86 | `56fc60d5-2242-4c36-802d-dced022c5854` | Complete file introduced |
| `extractor-provenance-v1.py` | `src/aletheia_forensis/provenance/extractor_provenance.py` | 186 | `bd6d65c3-fca3-443d-91ee-aa8b513efe36` | Complete file explicitly requested |
| `evidence-snapshot-v1.py` | `src/aletheia_forensis/evidence/snapshot.py` | 203 | `d9f7bf9e-5f37-4a4f-85b5-1bb74ae19ace` | Complete file explicitly requested |

All seven are stored under `recovered_artifacts/69793642-8adc-8326-82e6-56d4e22431c8/standalone-candidates/`. Each includes source conversation, raw message ID, payload ordinal and historical disposition.

## Version conflict identified
The same target path, `policy/snapshot_store.py`, has at least two complete replacement payloads in this conversation. The later replacement explicitly repairs a missing `persist_policy_snapshot` implementation and is described as authoritative at that point. Both versions are retained. Do not overwrite or discard v1; v2 is chronologically later but still requires comparison with subsequent 1c and 3-series changes.

## Other important historical state transitions
- A `util/` versus `utils/` naming disagreement is recorded in later messages; the conversation subsequently favors the observed `utils/` tree in one checkpoint, while earlier implementation paths use `util/`.
- Storage helper import paths also change between proposed code and observed tree (`storage.atomic` / `storage.locks`).
- Several payloads are commands, partial append snippets, test fragments, tree output or status claims—not complete source files.
- The conversation itself reports foundational modules as implemented and EvidenceSnapshot/EvidenceObject/EvidenceGap as not yet started at one checkpoint, followed by later implementation payloads. This is a chronological progression, not a single simultaneous state.

## Remaining 1b work
1. Extract complete test-file payloads and JSON schemas as standalone historical files.
2. Extract non-fenced source snippets and tree/terminal evidence with message provenance.
3. Compare every repeated target path across payloads and subsequent 1c/2a/3a sources.
4. Recover original source repository to determine which versions actually landed and ran.
5. Verify no hidden/non-fenced credentials or attachment payloads before broader publication.


## Recovery continuation — 2026-12-15

Git tree confirms eleven standalone candidates, not seven. The four omitted test entries were checked against the existing raw fenced extraction; each contains the matching payload body (outer whitespace excluded) and matching message provenance.

| Candidate | Payload | Raw message ID |
|---|---:|---|
| test-ids-primitives-v1.py | 37 | 302b34b4-18eb-4ea3-be0e-bc28a287509b |
| test-extractor-config-v1.py | 76 | 4e77dcf2-75f4-4758-9628-9c4e0c0883df |
| test-extractor-provenance-v1.py | 188 | bd6d65c3-fca3-443d-91ee-aa8b513efe36 |
| test-evidence-snapshot-v1.py | 204 | d9f7bf9e-5f37-4a59-9f5b-1bb74ae19ace |

Additional historical variants are preserved together in `recovered_artifacts/69793642-8adc-8326-82e6-56d4e22431c8/additional-historical-versions.md` (commit 4adabcdc1e94e1e2b2a2c0d3057107bf1660f50b). Twenty payloads: 41, 65, 66, 70, 78, 102, 105, 107, 147, 161–167, 199, 200, 209, 213. Includes canonical JSON, policy persistence, ID primitives, evidence snapshot, test variants, pytest configuration and 1c handoff. These are extracted historical versions, not twenty unique new files. No historical commands executed. Extraction ordinals are not chronological order.

Resume within 1b: compare raw message bodies to extraction and Markdown, recover non-fenced source/terminal evidence and attachment leads, classify remaining schema examples versus complete schemas, and reconcile version chronology. Original repository recovery is not applicable per user clarification. No completion certification yet.


## Non-fenced recovery continuation — 2026-12-15

Raw mapping has 133 nodes, all on current ancestry: 53 user text, 53 assistant text, 26 non-user-facing nodes and one empty root. All 106 visible text bodies occur in Markdown after outer whitespace trimming; this is a body containment check, not byte-identical export serialization. No metadata attachment records or non-string content parts detected. No external attachment availability inferred.

28 selected user messages preserved in `user-source-and-terminal-evidence.md` under the 1b recovery directory (0804894). Four user source bodies separately preserved under `user-source/`:

| File | Source message | Commit |
|---|---|---|
| canonical-json-user-v1.py | ad03df62-0470-42e1-81b9-4d61d8bba145 | 2c7e19a |
| canonical-json-user-v2.py | 97bca70c-7a60-44b3-95d7-9ef1cb24093d | 2e7e334 |
| atomic-user-v1.py | 030e942d-3f15-4997-881b-28f8c39506f2 | 1f54242 |
| locks-user-v1.py | b5131f6f-4431-42f5-a443-7eeaf8eec2f7 | 4e0788d |

The v2 canonical JSON conversational preamble is excluded from the standalone source, retained in the message archive. User source is historical, not canonical. Remaining: raw fenced extraction body comparison, schema/example classification and chronological version mapping; no exhaustive completion claim.


## 1b payload reconciliation checkpoint — 2026-12-15

All 217 existing extracted fenced bodies matched their raw source message after trailing whitespace trimming. Chronological register and all 14 JSON-labelled historical examples preserved in `recovered_artifacts/69793642-8adc-8326-82e6-56d4e22431c8/raw-payload-chronology-and-schema-examples.md` (dd35a19). These examples are not complete JSON Schema documents; no schemas synthesized. Version order mapped using active ancestry, not extraction ordinal. The bounded 1b continuation tasks are complete; extraction exhaustiveness and cross-conversation version reconciliation are not certified. Next artifact recovery target: 1c. No implementation or execution performed.

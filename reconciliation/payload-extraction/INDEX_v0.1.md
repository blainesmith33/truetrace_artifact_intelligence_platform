# Raw JSON Payload Extraction Index — v0.1

Prepared 2026-12-14.

## Coverage
- Source raw JSON exports processed: 48/48.
- Visible fenced code/text payloads extracted: 3,342.
- Payloads are stored as per-conversation files under this directory.
- Each payload records source message ID, role, channel, fence language, nearby filename/path hints and source order.
- Internal assistant thoughts/reasoning message types are excluded. Visible user, assistant and tool message text parts are included.
- Original raw JSON exports and Markdown exports remain unchanged.

## Per-conversation extraction counts
| Conversation | Fenced payloads extracted |
|---|---:|
| 1a | 178 |
| 1b | 217 |
| 1c | 62 |
| 2a | 69 |
| 2b | 75 |
| 3a | 21 |
| 3b | 109 |
| 3c | 27 |
| 4a | 7 |
| 4b | 88 |
| 4c | 62 |
| 5a | 32 |
| 5b | 67 |
| 5c | 75 |
| 5d | 43 |
| 5e | 35 |
| 6a | 2 |
| 6b | 154 |
| 6c | 4 |
| 6d | 72 |
| 7a | 17 |
| 8a | 4 |
| 8b | 105 |
| 8c | 62 |
| 8d | 8 |
| 9a | 117 |
| 9b | 32 |
| 9c | 36 |
| 9d | 26 |
| 9e | 44 |
| 9f | 88 |
| 9g | 113 |
| 9h | 81 |
| 9i | 275 |
| 9j | 64 |
| 9k | 54 |
| 9l | 110 |
| 9m | 72 |
| 9n | 148 |
| 9o | 99 |
| 9p | 113 |
| 10a | 0 |
| 11a | 12 |
| Analysis | 1 |
| Index-a | 64 |
| Index-b | 104 |
| Index-c | 67 |
| Index-d | 27 |
| **Total** | **3342** |

## Credential scanning and safety boundary
A limited pattern scan was applied to extracted fenced payload bodies for common private-key blocks, OpenAI/GitHub/AWS token shapes, bearer authorization headers and explicit password/API-key/token assignments. No matches were reported in these extracted fenced payloads.

This is not proof that the historical archive contains no secrets. The scan does not cover all non-fenced message text, image/file attachments, binary payloads, URLs, uncommon credential formats or every possible secret encoding. Before publishing/reconstructing an individual artifact, scan its complete content and surrounding source context. Preserve originals unchanged; redacted derivatives must record what was redacted and why.

## Interpretation
- A fenced block is a payload candidate, not automatically a complete standalone file.
- Filename/path hints are context, not proof of canonical path or final version.
- Repeated blocks may be successive revisions, partial snippets, examples, commands, test output or exact duplicates.
- The next stage must classify each payload as source file, schema, test, command, output/evidence, specification, decision, handoff, or non-artifact text; then hash and reconcile duplicates and revisions.
- No payload in this index is declared current implementation solely because it was extracted.

## Current extraction files
Each conversation has a matching `<conversation>-raw-fenced-payloads.md` file. This index is the directory-level manifest.

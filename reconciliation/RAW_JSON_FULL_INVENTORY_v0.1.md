# Raw JSON Reconciliation — Full Inventory Batch 01

Prepared 2026-12-14. All 48 raw JSON exports were fetched and parsed as JSON; this is a structural/message-count audit, not yet a complete payload-by-payload diff.

## Aggregate
- Exports parsed: 48/48.
- Raw JSON characters: 23,992,570.
- Mapping message records: 6,017.
- Raw role counts: 2,278 user, 3,600 assistant, 139 tool.
- Markdown visible role headers: 2,203 user, 2,049 assistant.
- Markdown role-header counts are not directly comparable to raw role totals: raw mappings include non-user-facing thoughts/reasoning, tool messages, code messages, multimodal messages and other channels. Some exports also show count discrepancies requiring message-level reconciliation.

## Per-export structural inventory
| Conversation | Raw chars | Raw messages | User | Assistant | Tool | Markdown User headers | Markdown Assistant headers |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1a | 654,895 | 196 | 78 | 109 | 9 | 77 | 68 |
| 1b | 430,407 | 132 | 53 | 79 | 0 | 53 | 53 |
| 1c | 266,550 | 80 | 34 | 46 | 0 | 33 | 33 |
| 2a | 498,643 | 136 | 58 | 75 | 3 | 54 | 45 |
| 2b | 274,039 | 86 | 32 | 49 | 5 | 30 | 29 |
| 3a | 479,396 | 152 | 61 | 83 | 8 | 60 | 40 |
| 3b | 383,660 | 112 | 43 | 64 | 5 | 43 | 43 |
| 3c | 148,350 | 46 | 14 | 29 | 3 | 14 | 13 |
| 4a | 295,169 | 80 | 37 | 43 | 0 | 34 | 31 |
| 4b | 382,095 | 91 | 29 | 58 | 4 | 29 | 28 |
| 4c | 300,896 | 73 | 26 | 43 | 4 | 26 | 26 |
| 5a | 446,996 | 144 | 72 | 72 | 0 | 70 | 25 |
| 5b | 381,693 | 92 | 30 | 58 | 4 | 26 | 25 |
| 5c | 511,183 | 142 | 52 | 82 | 8 | 40 | 40 |
| 5d | 462,623 | 92 | 31 | 60 | 1 | 29 | 29 |
| 5e | 277,900 | 90 | 35 | 54 | 1 | 34 | 34 |
| 6a | 245,255 | 74 | 36 | 38 | 0 | 35 | 20 |
| 6b | 586,063 | 118 | 56 | 60 | 2 | 54 | 51 |
| 6c | 235,410 | 90 | 45 | 45 | 0 | 44 | 45 |
| 6d | 286,587 | 92 | 44 | 47 | 1 | 44 | 43 |
| 7a | 334,917 | 96 | 36 | 59 | 1 | 35 | 35 |
| 8a | 253,499 | 84 | 35 | 43 | 6 | 35 | 27 |
| 8b | 504,058 | 141 | 59 | 81 | 1 | 59 | 57 |
| 8c | 612,168 | 141 | 45 | 95 | 1 | 45 | 45 |
| 8d | 179,438 | 58 | 22 | 36 | 0 | 21 | 21 |
| 9a | 418,244 | 130 | 51 | 79 | 0 | 48 | 48 |
| 9b | 413,195 | 113 | 37 | 74 | 2 | 34 | 34 |
| 9c | 418,486 | 89 | 35 | 54 | 0 | 31 | 30 |
| 9d | 490,766 | 100 | 43 | 57 | 0 | 33 | 32 |
| 9e | 491,767 | 138 | 61 | 77 | 0 | 58 | 41 |
| 9f | 789,548 | 163 | 49 | 110 | 4 | 48 | 48 |
| 9g | 986,429 | 255 | 86 | 167 | 2 | 86 | 83 |
| 9h | 558,497 | 157 | 56 | 101 | 0 | 56 | 56 |
| 9i | 943,953 | 253 | 108 | 145 | 0 | 104 | 104 |
| 9j | 720,042 | 168 | 50 | 115 | 3 | 49 | 48 |
| 9k | 475,270 | 136 | 52 | 84 | 0 | 52 | 52 |
| 9l | 719,587 | 215 | 69 | 143 | 3 | 69 | 69 |
| 9m | 528,630 | 178 | 70 | 108 | 0 | 69 | 69 |
| 9n | 1,187,644 | 269 | 80 | 185 | 4 | 79 | 79 |
| 9o | 1,007,642 | 171 | 55 | 96 | 20 | 53 | 54 |
| 9p | 1,836,762 | 194 | 70 | 121 | 3 | 68 | 67 |
| 10a | 14,439 | 2 | 1 | 1 | 0 | 1 | 1 |
| 11a | 126,452 | 38 | 19 | 19 | 0 | 19 | 17 |
| Analysis | 439,537 | 94 | 5 | 63 | 26 | 5 | 5 |
| Index-a | 497,653 | 146 | 71 | 75 | 0 | 71 | 68 |
| Index-b | 611,564 | 136 | 52 | 82 | 2 | 52 | 52 |
| Index-c | 579,037 | 165 | 69 | 96 | 0 | 68 | 62 |
| Index-d | 305,536 | 69 | 26 | 40 | 3 | 26 | 24 |

## Interpretation
1. All 48 raw files parsed successfully and their conversation IDs were read from the JSON.
2. Raw JSON preserves the full message mapping, message IDs, parent/child links, channels, content types, recipients, timestamps and tool messages.
3. Markdown exports are useful human-readable renderings, but message-header counts differ from raw mapping counts and cannot be used as completeness proof.
4. This pass did not yet compare each message payload byte-for-byte with the Markdown rendering, traverse alternate branches, extract every embedded file/payload, or validate referenced artifacts against original application source.
5. Conversation 9p is the largest raw export in this inventory at 1,836,762 characters. Large exports and tool-heavy exports require careful payload extraction.

## Required next action
Perform message-graph reconciliation: map raw message IDs and parent links to Markdown sections; classify user-facing text, assistant final/commentary, code, tool output, multimodal attachments and internal-only message types; preserve branch/attachment metadata; then extract standalone artifacts and calculate content hashes.

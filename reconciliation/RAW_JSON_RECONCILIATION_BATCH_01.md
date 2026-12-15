# Raw JSON Reconciliation — Batch 01

Prepared 2026-12-14. Initial schema and message-count audit.

## Source
- Conversation: Aletheia Forensis — Project Index (a)
- Conversation ID: 69754787-22fc-832d-b396-4abcd6a4e247
- Markdown: `TrueTrace/Aletheia Forensis a_ The Reel Forensics Engine – Project Index_69754787-22fc-832d-b396-4abcd6a4e247.md`
- Raw JSON: matching `.raw.json` file in the same directory.
- Raw JSON size retrieved: 497,653 characters.

## Parsed raw structure
- Conversation ID and title match the Markdown export.
- Mapping nodes: 147.
- Nodes containing messages: 146.
- Roles: 71 user, 75 assistant.
- Assistant content types/channels: 69 final text; 2 null-channel text; 2 reasoning_recap; 2 thoughts.
- Current node exists in mapping; walking parent links from current_node reaches 147 nodes and 146 messages.

## Markdown comparison
- Markdown role headers: 71 user, 68 assistant (139 total).
- Raw user messages: 71.
- Raw assistant messages: 75.
- Raw assistant messages with user-facing text content: 71 (69 final-channel + 2 null-channel text).
- Difference: three raw assistant text messages are not represented by the simple Markdown role-header count; four assistant reasoning/thought nodes are also not represented, as expected for non-user-facing internal message types.

## Reconciliation significance
The Markdown export is not a complete substitute for the raw JSON mapping. The raw JSON preserves message IDs, parent/child relationships, channels, recipients, status, timestamps and content types. The raw export must be parsed and compared message-by-message; simple line counts and visible role headers cannot certify completeness.

## Disposition
- Raw JSON parsed successfully.
- Conversation ID/title consistency confirmed.
- Message graph and role counts recorded.
- Exact message-level diff and payload-level artifact extraction remain outstanding.
- No source export modified.

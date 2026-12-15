# 9m — Physical file identity and executor integration

Source: `TrueTrace/9m. AI Operator _ Library Doctor_698cfce0-8c84-8328-95cb-e16bf456d6d3.md`. 72 matched fences; 14 individual historical payloads. All matched fences archived. Editorial block directories; heredoc wrappers removed.

## Findings
- Two location-index development runner revisions and duplicate runner replacement preserved, with diagnostic, persistence and approval test scripts.
- Content identity and physical occurrence are distinct. Location index maps one content hash to multiple relative paths. Instance-level redundancy branch emits one MARK_REDUNDANT item per multi-path hash, not per redundant occurrence. Target remains shared content ID; no path-specific target, explicit DuplicateObject proof or preconditions. Duplicate path strings can count as multiple occurrences. Index entries are not intersected with the filtered evidence set in this branch.
- Lexical path ordering is used for proposed retention, but selected paths are not carried in plan items. Pairwise branch retains hardcoded policy compatibility and quadratic comparisons. No quality-based retention or mislabel implementation.
- Historical nonempty plan e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340 remains dry_run_only. Dry run reports approval_request_allowed=false. ApprovalRequest nevertheless exists. Earlier stale report identity issue not shown repaired.
- Block 70 creates schema-valid APPROVED record programmatically with caller-supplied human_identity, then invokes apply. This is a wiring test, not independent authentication or evidence of approval eligibility. Executor accepts invocation despite false eligibility. No executable action tested here.
- Historical output APPLIED / RESOLVED, applied=0, skipped=1, errors=0. MARK_REDUNDANT skipped because executor supports only PROPOSE_RENAME and PROPOSE_MOVE. No filesystem mutation reported. Status APPLIED is misleading when every action skipped.
- Handoff frames informational redundancy versus reversible quarantine as sole remaining decision; this understates unresolved integrity and authorization gaps. No quarantine implementation or live approved mutation established here. No independent test replay or local AI inference.
- Actual persisted artifact bytes not independently recovered. Historical scripts including apply invocation are archived, not current execution instructions.

## Provenance
| File | Source opening fence or excerpt line |
|---|---:|
| block-28/dev_file_location_index.py | 2233 |
| block-31/dev_file_location_index.py | 2446 |
| block-35/dev-script.py | 2946 |
| block-39/dupe_mislabel_snapshot.py | 3291 |
| block-42/dev-script.py | 3823 |
| block-45/dev-script.py | 3942 |
| block-46/dev-script.py | 4024 |
| block-47/dev-script.py | 4110 |
| block-48/dev-script.py | 4153 |
| block-49/dev-script.py | 4205 |
| block-50/dev-script.py | 4300 |
| block-51/dev-script.py | 4402 |
| block-70/dev-script.py | 5793 |
| HANDOFF-9n-STATE.md | 6947 |

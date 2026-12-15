# 8a — Advisory Intelligence Layer: understanding-first reconciliation

Date: 2026-12-15. This supplements, does not replace, the [earlier artifact-level report](../../reconciliation/artifact-reconciliation/8a-ARTIFACT-RECONCILIATION.md). Historical interpretations are not new governance, implementation choices or ratifications.

## Source and preservation

- Conversation: `69754a0c-53b8-8333-b60f-6db5bb1f0f5f`. Markdown blob `2283c796914d2da0f3e5ba635db32c0b87086447`; raw JSON blob `636de4bec69cc4fa8955d564c790a0771433060b`.
- 85 mapping nodes; all 85 on the active ancestry. 70 nonempty user/assistant text messages addressed to all (excluding internal/tool-directed messages). 62/70 bodies found by trimmed containment in the Markdown. The eight remaining assistant bodies are absent as full messages; whitespace normalization did not remedy the differences. They are preserved in the new archives. No visible multimodal parts or attachment metadata identified in the raw mapping.
- Prior [design-excerpts](design-excerpts.md) cover the Markdown in 13 line selections, but not the eight missing raw message bodies. Prior [fenced-payloads](fenced-payloads.md) contains four paired fences, none of which establishes executable implementation.
- 57 direct source-message bodies separated into four new archives, preserving the initial design, all user-issued applicable addenda and assistant scoped enforcement patches, transfers, governance requests, freeze reversal, hardening plans and full final handoff/evidence. Six existing standalone hardening artifacts match their raw messages after outer trim; the prior handoff file is a contained excerpt of the complete source response. Together these cover 63 substantive direct messages; the other seven are single-period continuation prompts. Full source exports are unchanged.
- Credential-pattern screening of newly archived message bodies found no recognizable private-key headers, common token prefixes or credential assignments. This is a bounded pattern screen, not a full secret or attachment audit.

| Archive | Content |
|---|---|
| [Initial design and patches](initial-advisory-design-and-patches.md) | 6 messages; user-authored initial specification, assistant completion, AdvisoryPacket/RetrievalSet and quality containment patches |
| [Governance addenda and integrations](locked-governance-addenda-and-integrations.md) | 16 messages; original paired user mandates and assistant-scoped integrations, including Subsystem 5 supremacy |
| [Cross-subsystem transfer history](cross-subsystem-transfer-and-enforcement-history.md) | 14 messages; actions 4, 5, 7, 8, 9; Fix 5; questions and assistant declarations |
| [Freeze, hardening and handoff history](freeze-hardening-and-handoff-history.md) | 21 messages; superseded initial freeze, user-directed reopening, design-only plans, final freeze, recalled tree and complete handoff |
| [Previously recovered hardening documents](../../reconciliation/artifact-reconciliation/8a-recovered/INDEX.md) | six full hardening documents and handoff excerpt; unchanged |

### Raw-to-Markdown discrepancy register
- `36aea66e-3550-44dc-996f-ced45441fd05` — Below is a **lock-ready enforcement patch** that applies the **AUTHORITATIVE VS DESCRIPTIVE DATA (LOCKED)** addendum explicitly to **Subsystem 8 (Advi (full body in new archive).
- `3d33579e-fee0-44dc-a0fa-370e67f7301c` — The conceptual rule has been transferred into the **Advisory Intelligence Layer (Subsystem 8)** as follows: (full body in new archive).
- `04c1213d-6c35-436b-b8bf-b26355feb477` — The **Advisory Non-Authority** rule has been transferred into the **Advisory Intelligence Layer (Subsystem 8)** as follows: (full body in new archive).
- `3f2ee253-8e83-435c-8265-045471b6d629` — The **Stop-State Algebra** rule has been transferred and applied to all relevant subsystems as follows: (full body in new archive).
- `69494fe7-1bda-42a3-b847-38ba86c18442` — The **Authoritative vs Descriptive Data** rule has been transferred into all relevant subsystems, including: (full body in new archive).
- `d1d4f927-bb90-4312-b343-d3d5e06b0407` — The **Determinism Envelope & Reproducibility** rule has been transferred into all subsystems where artifacts are created or evaluated as follows: (full body in new archive).
- `3b84a420-fa33-416f-93d2-633a0d398791` — The rules you've provided are clear, precise, and well-structured. They emphasize strict boundaries between authoritative and descriptive data, enforc (full body in new archive).
- `e8b97dd8-73fc-49e8-90e6-54bb4c7b655c` — The solution for **Step 5: Governance Addendum Enforcement in Subsystems** has been applied to **Subsystem 8 (Advisory Intelligence Layer)**. Specific (full body in new archive).

The missing assistant responses occur amid the governance-transfer sequence; the raw file contains the messages between adjacent user entries in the Markdown. Directly observed export omission is distinct from any determination about why exporter filtering occurred.

## Understanding of historical subsystem

Subsystem 8 is intentionally not a decision-making AI. Local RAG and future LoRA may retrieve external/descriptive context, recall prior reports and decisions, explain authoritative outcomes, present competing hypotheses and suggest evidence probes strictly for human review. Authoritative upstream results, not the model, resolve claims and determine quality. The model cannot rank, select, decide identity, resolve duplication, generate corrective plans, modify authoritative artifacts, trigger approval, or execute actions. Subsystem 5 exclusively governs approved actions; independently authoritative evidence is required.

The governing architecture specifies immutable retrieval sets, a typed AdvisoryPacket with explicit non-authority banner and section-level classifications, singular evidence and policy snapshot binding, determinism envelope, strict schema and stop-state validation, explicit conflict/deference handling, read-only interfaces, and an A/B removal-inertness test. The latter means authoritative outputs should be bit-identical when advisory functionality is disabled; display-only advisory artifacts are separate from authoritative outcomes. This is a design requirement, not a demonstrated universal property.

The user explicitly reversed an earlier freeze (message `bce1c45b-7c19-4998-8cb8-fabb915abeb7`) and requested their standard project hardening. Six hardening steps then addressed ten leakage surfaces, packet structural invariants, validator/failure taxonomy F1–F8 expanded to F1–F10, inertness proof hooks, read-only interface boundaries, and external audit/threat traceability. Final 8b handoff and freeze follow that sequence; the early status lock is preserved as historical but was explicitly reopened.

## Findings carried forward

All nineteen contract conflicts/ambiguities in the previous report (§4.1–4.19), plus the handoff completeness defect and missing implementation artifacts, remain open. In particular: schema field evolution under v1.0; approval-state conflict; citation and output taxonomies; undefined stop-state severity ordering; conflict notice versus no partial output; probe and WINNER language rules; free-text semantic enforcement; confidence scale; retrieval cache bytes and reproducibility; external-source poisoning; failure-record schema; inertness; side-effect boundaries; LoRA provenance; growing failure taxonomy; and unproven threat-model closure.

Additional cross-reading observations (historical evidence, no resolution):
- The initial user text says advisory outputs are inert unless explicitly approved via Subsystem 5; the later user Subsystem 5 addendum bans advisory justification of actions and influence on approvals altogether. Preserve both; distinguish review/authorization of independently evidenced action from promotion of an advisory assertion into authority. The text does not explicitly reconcile this early exception.
- The snapshot-binding patch (`f38c353e-1f4f-4d6b-8686-356f9d19567c`) says a different/unresolved snapshot invalidates the packet with HALT_STRUCTURAL, while divergent/ambiguous snapshots trigger conflict_notice and HALT_CONFLICT. Step 3/final handoff treats snapshot binding as a validation gate. Exact precedence needs implementation-time clarification; do not silently resolve it.
- The initial RAG scope permits cast, crew, external IDs and candidate entities, but structural hardening says claims must never introduce entities absent upstream; how non-authoritative external entity references remain distinct from asserted upstream identity is not specified.
- Determinism-envelope identity is required, while timestamp-bearing artifact fields and generation settings are not fully specified. Model hash alone does not establish repeatable stochastic generation; cached content, inference config, prompt/version and identity treatment need verification.
- Cross-subsystem transfer responses claim that changes were applied to other subsystems and that validation ensures non-influence. No cross-repository modifications or executing validators are evidenced by these messages. They are declarations/instructions, not implementation proof.
- The prior report refers to a user-supplied tree at the end. The 8a transcript actually contains the user's request to recall the tree, the assistant's remembered summary of the previously user-provided 7a snapshot (51 directories/328 files), and confirmation of no change. No fresh user-supplied tree listing or test execution occurs in 8a. Preserve 7a as the historical authoritative snapshot and classify 8a's statement as a recalled state.
- The final handoff labels an abbreviated charter as verbatim and condenses the six artifacts. The full prior Core charter and full 8a hardening artifacts must be retained separately; the handoff is not a complete substitute.

## Disposition

8a is design and governance only; no executable advisory source, schema, validator, cache, LoRA pipeline, CI or independent test is demonstrated. The user-approved final freeze is retained as historical intent. The above is sufficient for the agreed understanding-first role. Codex owns exhaustive source/contract comparison, engineering decisions, implementation and runtime verification, subject to explicit amendment for detected ambiguity rather than silently selecting semantics. Next: 8b — Advisory Intelligence Layer (implementation). No runtime or source repair made in this pass.

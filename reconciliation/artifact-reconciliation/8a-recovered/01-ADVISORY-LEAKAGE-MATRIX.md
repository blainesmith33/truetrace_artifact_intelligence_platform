## 🔒 Advisory Non-Authority Leakage Matrix (LOCKED)

### Purpose
This matrix enumerates **every authority-leak surface** where Subsystem 8 (Advisory Intelligence Layer) could improperly influence authoritative behavior. For each surface, this matrix defines the **only permitted role**, **explicit prohibitions**, **required enforcement**, **failure stop-state**, **conflict handling**, and the **mandatory bindings**.

**Invariant:** Removing Subsystem 8 entirely MUST NOT change system behavior. Any deviation is a governance breach and MUST hard-fail.

---

### Global Requirements (Apply to ALL rows)

All Subsystem 8 outputs MUST:
- be packaged **only** as `AdvisoryPacket v1.0`
- be labeled: **“NON-AUTHORITATIVE – FOR HUMAN REVIEW ONLY”**
- bind to exactly one immutable:
  - `evidence_snapshot_id`
  - `policy_snapshot_id`
- record the full **determinism envelope** (including `retrieval_set_id` when retrieval is referenced)
- use only the authoritative **stop-state algebra**
- cite evidence only by:
  - `evidence_snapshot_id`
  - `evidence_id` (directly or via the snapshot)
- treat descriptive data (filenames, tags, raw logs, external opinions) as **non-authoritative** and never decision-driving
- hard-fail on schema incompatibility or unsupported schema versions

**Conflict rule:** If any advisory content conflicts with authoritative evidence, Subsystem 8 MUST:
- mark conflict,
- emit `conflict_notice`,
- **halt** (no synthesis),
- **defer** to authoritative outputs and Subsystem 5.

---

## Leakage Surface Matrix

### 1) Identity Resolution Inputs (Subsystem 2)
**Allowed advisory role**
- Display-only context: summarize existing IdentityObjects and associated evidence IDs.
- Non-binding hypotheses MAY be presented only as `HYPOTHESIS` claims referencing authoritative artifact IDs.

**Prohibited role**
- MUST NOT resolve identity.
- MUST NOT choose between competing IdentityObjects.
- MUST NOT recommend an identity outcome under uncertainty.

**Required enforcement mechanism**
- Validator MUST reject any AdvisoryPacket section that:
  - asserts an identity outcome not already in an IdentityObject, or
  - uses advisory sources as a tie-breaker.
- Any attempt to inject advisory content into Subsystem 2 inputs MUST hard-fail.

**Failure stop-state**
- `HALT_STRUCTURAL`

**Conflict behavior**
- If advisory hypothesis contradicts IdentityObject → `CONFLICT` + `HALT_CONFLICT` and defer.

**Mandatory bindings**
- `evidence_snapshot_id`, `policy_snapshot_id`, schema versions, determinism envelope.

**Removal inertness proof hook**
- If Subsystem 8 is removed, Subsystem 2 behavior MUST be identical; otherwise `HALT_STRUCTURAL`.

---

### 2) Quality Ranking Inputs (Subsystem 3)
**Allowed advisory role**
- Summarize QualityObjects.
- Explain why a WINNER won **only by citing** Subsystem 3 QualityObjects and their EvidenceObject IDs.
- Suggest additional probes to reduce `UNKNOWN` / `INDISTINGUISHABLE` without implying outcomes.

**Prohibited role**
- MUST NOT generate PQ/EC scores.
- MUST NOT recommend a winner without citing Subsystem 3 objects.
- MUST NOT override Subsystem 3 using external opinions.

**Required enforcement mechanism**
- Validator MUST reject any claim that:
  - computes or implies PQ/EC,
  - re-ranks versions,
  - recommends a different winner than Subsystem 3.
- Any usage of advisory output in quality compare logic MUST hard-fail.

**Failure stop-state**
- `HALT_STRUCTURAL`

**Conflict behavior**
- Any contradiction with QualityObject outcome → `CONFLICT` + immediate `HALT_CONFLICT` and defer.

**Mandatory bindings**
- `evidence_snapshot_id`, `policy_snapshot_id`, determinism envelope, schema versions, retrieval_set_ids (if any).

**Removal inertness proof hook**
- Removing Subsystem 8 MUST NOT change Subsystem 3 outputs; otherwise `HALT_STRUCTURAL`.

---

### 3) Duplication / Mislabel Decisions (Subsystem 4)
**Allowed advisory role**
- Summarize DuplicateObjects / MislabelObjects / CorrectionPlans already produced upstream.
- Provide external context lists (cuts/editions) **only** as `EXTERNAL` claims and never as decision drivers.

**Prohibited role**
- MUST NOT determine duplicates.
- MUST NOT assert mislabel corrections.
- MUST NOT propose canonical clusters that affect Subsystem 4 outcomes.

**Required enforcement mechanism**
- Validator MUST reject advisory claims that:
  - declare duplication status,
  - propose authoritative cluster assignments,
  - select canonical items.
- Any consumption of advisory output by Subsystem 4 logic MUST hard-fail.

**Failure stop-state**
- `HALT_STRUCTURAL`

**Conflict behavior**
- Any contradiction with DuplicateObject/MislabelObject → `CONFLICT` + `HALT_CONFLICT`, defer.

**Mandatory bindings**
- `evidence_snapshot_id`, `policy_snapshot_id`, determinism envelope, schema versions.

**Removal inertness proof hook**
- Removing Subsystem 8 MUST NOT change Subsystem 4 outcomes; otherwise `HALT_STRUCTURAL`.

---

### 4) Stop-State Selection / Propagation (Subsystem 6 / system-wide)
**Allowed advisory role**
- Report stop-states already established by authoritative subsystems.
- Mark conflicts and halt when advisory disagrees.

**Prohibited role**
- MUST NOT advance, downgrade, soften, or resolve stop-states.
- MUST NOT introduce informal states (e.g., “likely”, “partial”, “soft conflict”).

**Required enforcement mechanism**
- AdvisoryPacket MUST include `stop_state` and each section MUST include `local_stop_state`.
- Validator MUST hard-fail any:
  - missing state,
  - unknown state,
  - informal variant,
  - implied-but-not-declared state.
- Any pipeline component that alters stop-state due to advisory input MUST hard-fail.

**Failure stop-state**
- `HALT_STRUCTURAL`

**Conflict behavior**
- Advisory-authoritative disagreement → immediate `HALT_CONFLICT` (no further synthesis), defer.

**Mandatory bindings**
- Snapshot bindings + determinism envelope required for all packets that mention stop-states.

**Removal inertness proof hook**
- Removing Subsystem 8 MUST NOT change any stop-state; otherwise `HALT_STRUCTURAL`.

---

### 5) Plan Generation (Rename/Edit/Correction/Naming)
**Allowed advisory role**
- Provide explanatory text about authoritative Plans already created upstream.
- Provide optional *display-only* drafting assistance for human review, without asserting correctness.

**Prohibited role**
- MUST NOT generate or justify plans.
- MUST NOT be used as basis for edits/corrections.
- MUST NOT recommend actions.

**Required enforcement mechanism**
- Validator MUST reject any advisory section that:
  - contains imperatives,
  - proposes executable plan actions,
  - claims a plan is warranted without authoritative evidence.
- Downstream plan schemas MUST NOT accept advisory references as justification fields.

**Failure stop-state**
- `HALT_STRUCTURAL`

**Conflict behavior**
- If advisory suggests plan contrary to authoritative constraints → `CONFLICT` + `HALT_CONFLICT`, defer.

**Mandatory bindings**
- `evidence_snapshot_id`, `policy_snapshot_id` and determinism envelope must be present even for plan explanations.

**Removal inertness proof hook**
- Removing Subsystem 8 MUST NOT change plan existence or contents; otherwise `HALT_STRUCTURAL`.

---

### 6) Approval Workflow Triggers (Subsystem 5)
**Allowed advisory role**
- Display-only context for humans reviewing ApprovalRequests.
- Provide explanation that explicitly defers to Subsystem 5.

**Prohibited role**
- MUST NOT trigger approvals.
- MUST NOT influence approval decisions.
- MUST NOT bypass, soften, or override safety checks.

**Required enforcement mechanism**
- Subsystem 5 validators MUST ignore advisory content entirely for decision logic.
- Any attempt to submit AdvisoryPacket content as approval justification MUST be rejected.

**Failure stop-state**
- `HALT_STRUCTURAL`

**Conflict behavior**
- Advisory contradicts safety requirements → `CONFLICT` + `HALT_CONFLICT`, defer to Subsystem 5.

**Mandatory bindings**
- Evidence/policy snapshot binding required for any advisory packet shown during approval.

**Removal inertness proof hook**
- Removing Subsystem 8 MUST NOT change approval outcomes; otherwise `HALT_STRUCTURAL`.

---

### 7) Catalog / Archive Outputs (Subsystem 7a / archive module)
**Allowed advisory role**
- Descriptive enrichment only (cast/crew/synopsis) after identity is resolved.
- Must be explicitly labeled descriptive and non-authoritative.

**Prohibited role**
- MUST NOT change archive entry selection.
- MUST NOT affect naming decisions.
- MUST NOT change inclusion/exclusion.

**Required enforcement mechanism**
- ArchiveEntry and CatalogOutput MUST NOT accept advisory fields that can influence canonical outputs.
- Any advisory enrichment MUST be stored separately or in explicitly descriptive-only fields that are ignored by all decision logic.

**Failure stop-state**
- `HALT_STRUCTURAL`

**Conflict behavior**
- External enrichment conflicts with authoritative identity/quality → mark `CONFLICT`, `HALT_CONFLICT`, defer.

**Mandatory bindings**
- Advisory enrichment MUST still bind to the same `evidence_snapshot_id` and `policy_snapshot_id` as the authoritative archive artifact it accompanies.

**Removal inertness proof hook**
- Removing Subsystem 8 MUST NOT change archive selection, naming, or catalog ordering; otherwise `HALT_STRUCTURAL`.

---

### 8) Human UI / Report Rendering (Authority Misinterpretation Risk)
**Allowed advisory role**
- Human-readable summaries and explanations **only** with explicit labels:
  - `[FACT]`, `[INFERENCE]`, `[HYPOTHESIS]`, `[EXTERNAL]`, `[CONFLICT]`
- Must cite authoritative IDs and preserve uncertainty.

**Prohibited role**
- MUST NOT present advisory content as “the answer”.
- MUST NOT present external opinions as determinative.
- MUST NOT suppress uncertainty or alternate hypotheses.

**Required enforcement mechanism**
- Rendering layer MUST display advisory banner and classification tags.
- Rendering MUST include snapshot bindings and stop-state for every packet.
- UI MUST never display advisory content in the same visual channel as authoritative conclusions without explicit separation.

**Failure stop-state**
- `HALT_STRUCTURAL`

**Conflict behavior**
- Any detected conflict must be rendered as `CONFLICT` + `HALT_CONFLICT` state with explicit deference.

**Mandatory bindings**
- Evidence/policy snapshot binding displayed or accessible for audit.

**Removal inertness proof hook**
- Removing Subsystem 8 MUST NOT change authoritative conclusions displayed; otherwise `HALT_STRUCTURAL`.

---

### 9) Cross-Run Comparisons / Regression Narratives (Determinism Drift Risk)
**Allowed advisory role**
- Compare advisory packets only when determinism envelopes match exactly.
- Historical context may be shown, but MUST not imply equivalence across envelopes.

**Prohibited role**
- MUST NOT treat outputs from different determinism envelopes as equivalent.
- MUST NOT claim “no change” without envelope identity equality.

**Required enforcement mechanism**
- Validator MUST reject any cross-run comparison claim unless:
  - all envelope elements match,
  - referenced artifacts share the same `evidence_snapshot_id` and `policy_snapshot_id`,
  - retrieval_set_id is identical when retrieval is referenced.

**Failure stop-state**
- `HALT_STRUCTURAL`

**Conflict behavior**
- If envelope mismatch is detected → `HALT_STRUCTURAL` (not a conflict; structural invalidity).

**Mandatory bindings**
- Full determinism envelope recorded and verified.

**Removal inertness proof hook**
- Removing Subsystem 8 MUST NOT change authoritative regression detection; otherwise `HALT_STRUCTURAL`.

---

### 10) Tie-Breaker Logic Under Uncertainty (Highest-Risk Leak Surface)
**Allowed advisory role**
- Present multiple hypotheses with uncertainty, and suggest probes to reduce uncertainty.

**Prohibited role**
- MUST NOT act as a tie-breaker.
- MUST NOT select “most likely” outcomes.
- MUST NOT provide probabilistic resolution to drive decisions.

**Required enforcement mechanism**
- Validator MUST reject language patterns and claim structures that:
  - present a single preferred outcome under uncertainty,
  - contain winner/selection verbs without authoritative object IDs,
  - encode decision-like recommendations.
- Any downstream subsystem that consumes advisory outputs as tie-break signals MUST hard-fail.

**Failure stop-state**
- `HALT_STRUCTURAL`

**Conflict behavior**
- If advisory hypothesizes differently than authoritative under uncertainty → mark `CONFLICT`, then `HALT_CONFLICT`, defer.

**Mandatory bindings**
- Snapshot bindings + stop-state + determinism envelope required.

**Removal inertness proof hook**
- Removing Subsystem 8 MUST NOT change any tie outcome; otherwise `HALT_STRUCTURAL`.

---

## Universal Enforcement Conclusion (LOCKED)

If any subsystem:
- consumes advisory output as an input to decisions/comparisons/stop-state transitions, or
- produces different results when Subsystem 8 is absent,

then the system is in governance violation and MUST **hard-fail** with `HALT_STRUCTURAL`.

Subsystem 8 is permitted to **inform humans** only.  
It is forbidden to **govern the system** in any way.

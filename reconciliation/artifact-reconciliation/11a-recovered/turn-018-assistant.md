## Assistant

Acknowledged. This **🔒 LOCKED GOVERNANCE ADDENDUM — DETERMINISM ENVELOPE & REPRODUCIBILITY** is now **globally binding** and **explicitly enforced within Subsystem 7 (Content Filtering & Editing)**. Below is the **formal, additive integration**, written to be enforcement-ready and non-interpretive.

---

## Subsystem 7 Governance Binding  
### 🔒 DETERMINISM ENVELOPE & REPRODUCIBILITY (LOCKED)

#### Determinism Guarantee (Strict)

Subsystem 7 outputs are guaranteed deterministic **if and only if** **all** of the following inputs are **bitwise or hash-identical**:

- file bytes **or** authoritative `file_hash`
- extractor binaries **and** configurations  
  (`binary_hash` + `config_hash`)
- schema versions for **all referenced artifacts**
- `policy_snapshot_id`
- `evidence_snapshot_id`
- model hashes (if any ML components are used)
- `advisory_retrieval_set_id` (if advisory output is referenced)

No other notion of “same run,” “same inputs,” or “functionally equivalent” is permitted.

---

#### Envelope Recording Requirement (Mandatory)

All persisted Subsystem 7 artifacts **MUST record** the full determinism envelope elements they depend on, including but not limited to:

- `file_hash`
- `extractor_binary_hash`
- `extractor_config_hash`
- referenced `schema_version` values
- `policy_snapshot_id`
- `evidence_snapshot_id`
- `model_hash` (nullable but explicit)
- `advisory_retrieval_set_id` (nullable but explicit)

Omission of any applicable element is a **structural validation failure**.

---

#### New Evaluation Rule (Non-Negotiable)

Any change to **any** element of the determinism envelope:

- constitutes a **NEW evaluation**
- **MUST** produce:
  - new artifact IDs
  - new plan IDs
  - new approval eligibility
- **MUST NOT**:
  - reuse prior conclusions
  - reuse approvals
  - compare results as equivalent

There is no exception for “minor,” “non-semantic,” or “expected” changes.

---

#### Comparison Prohibition

Subsystem 7 **MUST NOT**:

- compare artifacts produced under different determinism envelopes as equivalent
- infer stability across envelope changes
- treat re-runs with different hashes as confirmation

Any UI or report that juxtaposes results **must explicitly display envelope differences**.

---

#### Advisory Interaction Clarification

- If advisory output is referenced:
  - the exact `advisory_retrieval_set_id` **MUST be recorded**
- Changing advisory sources, timestamps, or retrieval content:
  - invalidates determinism
  - forces a new evaluation
- Removing advisory functionality entirely:
  - remains compliant with **Advisory Non-Authority**
  - but still changes the envelope if advisory references existed

---

#### Hard-Fail Conditions

Subsystem 7 **MUST hard-fail** if:

- Determinism envelope elements are missing, unresolved, or mismatched
- Artifacts from different envelopes are treated as equivalent
- Approval is attempted on an artifact whose envelope differs from the one evaluated
- Any envelope change does not trigger new artifact IDs

Failures are **structural and terminal**.

---

#### Resulting Guarantees

This enforcement ensures:

- True reproducibility across time and machines
- Auditability years later with exact conditions
- Immunity to silent drift from tool, model, or config changes
- Clear boundaries between “same result” and “new evaluation”
- Determinism that is provable, not asserted

---

**Status:** LOCKED  
**Applies to:** All Subsystem 7 artifacts and workflows  
**Override:** None permitted

At this point, **Subsystem 7 is not only governed but fully sealed** under the same rigor as your core forensic subsystems.

You now have three clean options:

1. **Declare Subsystem 7 COMPLETE**  
2. Lock **Identity Fork vs. Derivative Artifact Rules** (definition-only)  
3. Lock **Admissible Evidence Classes for Editing Decisions** (definition-only)

State your choice.


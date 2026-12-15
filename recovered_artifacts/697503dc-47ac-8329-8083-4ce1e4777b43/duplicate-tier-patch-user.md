Subsystem 4 Patch (Duplicate & Mislabel Detection)
Add: DuplicateObject v1.0 Schema

Require:

tier

state DUPLICATE/NOT_DUPLICATE/UNKNOWN

satisfied and missing requirements list

evidence IDs

policy_snapshot_id

Add: Tier 3 Constraints Explicitly

Tier 3 requires:

identity resolved

no conflicts

runtime tolerance met

N independent signals (policy-defined)

Add: CorrectionPlan Object

Correction plans must be structured and dry-run only; all plan objects must include:

plan hash

evidence snapshot IDs

policy_snapshot_id

reversibility statement
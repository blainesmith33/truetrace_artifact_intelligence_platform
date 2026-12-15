Subsystem 4 (Duplicate & Mislabel Detection)
Add: Consumption Rules for Subsystem 3 Outputs (LOCKED)

Subsystem 4 may use Subsystem 3 outputs only within identity scopes already established by Subsystem 2.

Rules:

Subsystem 4 MUST NOT interpret PQ/EC as evidence of identity correctness.

Subsystem 4 MUST NOT use catalog metadata to override Subsystem 3 PQ conclusions.

Subsystem 4 MUST treat UNKNOWN and INDISTINGUISHABLE as blockers for automated duplicate resolution outcomes.

Add: Decision Preconditions (LOCKED)

Any duplicate or mislabel recommendation that depends on “which version to keep” MUST require:

valid QualityObject v1.0 for each candidate file

same policy_family_id across compared objects

no PQ_MONOTONICITY_VIOLATION in the identity scope

outcome is not UNKNOWN unless human explicitly approves proceeding
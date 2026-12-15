import pytest

from aletheia_forensis.operator.build import build_operator_run


def _base_run():
    return {
        "schema_id": "https://aletheia-forensis/schemas/operator/OperatorRunSchema_1.json",
        "schema_version": "1.0",
        "operator_run_id": "oprun_placeholder",

        "evidence_snapshot_id": "evsnap_1",
        "policy_snapshot_id": "polsnap_1",
        "toolchain_manifest_id": "toolchain_1",

        "operator_scope": {
            "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
            "schema_version": "1.0",
            "identity_scope_ids": ["id1"],
            "allowed_issue_types": ["DUPLICATE"],
        },

        "doctor_report_ids": ["dr_b", "dr_a"],
        "correction_plan_ids": [],
        "operator_stop_state": "UNKNOWN_PENDING",

        "determinism": {
            "doctor_report_ids": ["dr_b", "dr_a"],
            "correction_plan_ids": [],
            "model_hash": None,
            "advisory_retrieval_set_id": None,
        },
        "created_at": "2026-02-02T00:00:00Z",
    }


def test_operator_run_requires_some_reference():
    run = _base_run()
    out = build_operator_run(run)
    assert out["operator_run_id"].startswith("oprun_")

    run2 = _base_run()
    run2["doctor_report_ids"] = []
    run2["determinism"]["doctor_report_ids"] = []
    run2["correction_plan_ids"] = []
    run2["determinism"]["correction_plan_ids"] = []
    with pytest.raises(ValueError):
        build_operator_run(run2)


def test_operator_run_id_order_invariant():
    r1 = _base_run()
    out1 = build_operator_run(r1)

    r2 = _base_run()
    r2["doctor_report_ids"] = list(reversed(r2["doctor_report_ids"]))
    r2["determinism"]["doctor_report_ids"] = list(reversed(r2["determinism"]["doctor_report_ids"]))
    out2 = build_operator_run(r2)

    assert out1["operator_run_id"] == out2["operator_run_id"]

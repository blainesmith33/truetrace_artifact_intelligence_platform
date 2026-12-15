from aletheia_forensis.operator.build import build_doctor_report


def _base_report():
    return {
        "schema_id": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json",
        "schema_version": "1.0",
        "doctor_report_id": "dr_placeholder",

        "evidence_snapshot_id": "evsnap_1",
        "policy_snapshot_id": "polsnap_1",
        "toolchain_manifest_id": "toolchain_1",

        "operator_scope": {
            "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
            "schema_version": "1.0",
            "identity_scope_ids": ["id2", "id1"],
            "allowed_issue_types": ["MISLABEL", "DUPLICATE"],
        },

        "inputs": [
            {"artifact_id": "a2", "schema_key": "quality_object", "authoritative": True},
            {"artifact_id": "a1", "schema_key": "duplicate_cluster", "authoritative": True},
        ],

        "findings": [
            {
                "finding_code": "X",
                "severity": "ACTIONABLE",
                "stop_state": "RESOLVED",
                "authoritative_refs": ["r2", "r1"],
                "recommended_action": "EMIT_CORRECTION_PLAN",
                "explanation": "hello",
            },
            {
                "finding_code": "Y",
                "severity": "WARNING",
                "stop_state": "UNKNOWN_PENDING",
                "authoritative_refs": ["r3"],
                "explanation": "world",
            },
        ],

        "determinism": {
            "input_artifact_ids": ["a2", "a1"],
            "model_hash": None,
            "advisory_retrieval_set_id": None,
        },
        "created_at": "2026-02-02T00:00:00Z",
    }


def test_doctor_report_id_order_invariant():
    r1 = _base_report()
    out1 = build_doctor_report(r1)

    r2 = _base_report()
    r2["inputs"] = list(reversed(r2["inputs"]))
    r2["findings"] = list(reversed(r2["findings"]))
    r2["findings"][0]["authoritative_refs"] = list(reversed(r2["findings"][0]["authoritative_refs"]))
    r2["determinism"]["input_artifact_ids"] = list(reversed(r2["determinism"]["input_artifact_ids"]))
    out2 = build_doctor_report(r2)

    assert out1["doctor_report_id"] == out2["doctor_report_id"]


def test_doctor_report_id_ignores_explanation_text():
    r1 = _base_report()
    out1 = build_doctor_report(r1)

    r2 = _base_report()
    r2["findings"][0]["explanation"] = "changed explanation"
    r2["findings"][1]["explanation"] = "changed explanation 2"
    r2["created_at"] = "2026-02-03T00:00:00Z"
    out2 = build_doctor_report(r2)

    assert out1["doctor_report_id"] == out2["doctor_report_id"]

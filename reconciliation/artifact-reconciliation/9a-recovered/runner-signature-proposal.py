def run_operator(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    scope: OperatorScope,
    allow_advisory: bool,
) -> OperatorRun:
    ...

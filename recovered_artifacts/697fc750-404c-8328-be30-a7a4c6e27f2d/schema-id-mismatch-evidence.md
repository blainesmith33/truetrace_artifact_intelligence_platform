# Original user schema loader and failure evidence

Recovery date: 2026-12-15. Conversation 697fc750-404c-8328-be30-a7a4c6e27f2d. Raw source blob `f5db41978cf03700b221a706aebba8653a9494f3`, Markdown blob `5c2a14f0a533f7415e878340e5bebd1b3862b845`. Historical source messages preserved as evidence, not new approvals or executable instructions.

## Source user message `ad2d10e4-ab47-467a-b862-7844bbea0687`

        # Enforce draft dialect
        schema_dialect = schema.get("$schema")
        if schema_dialect != _EXPECTED_DRAFT_2020_12:
            raise RuntimeError(
                f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
            )
    
        # Enforce stable schema identity
        expected_id = _EXPECTED_SCHEMA_IDS.get(filename)
        if expected_id is not None:
            actual_id = schema.get("$id")
            if actual_id != expected_id:
>               raise RuntimeError(
                    f"Schema $id mismatch for {filename}: expected {expected_id!r}, got {actual_id!r}"
                )
E               RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory/AdvisoryPacketSchema_1.json', got 'https://aletheia-forensis/schemas/advisory/AdvisoryPacketSchema_1.json'

src/aletheia_forensis/advisory/load.py:81: RuntimeError
_____________________________________ test_invalid_source_reference_hard_fails _____________________________________

    def test_invalid_source_reference_hard_fails():
>       schema = load_retrieval_set_schema_v1()
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/advisory/tests/test_retrieval_set.py:56: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/advisory/load.py:37: in load_retrieval_set_schema_v1
    return _load_schema_json("RetrievalSetSchema_1.json")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

filename = 'RetrievalSetSchema_1.json'

    def _load_schema_json(filename: str) -> Dict[str, Any]:
        """
        Load a schema JSON from src/aletheia_forensis/advisory/schemas/.
    
        Uses package resources so it works the same in:
        - editable installs
        - wheels
        - tests
    
        HARD FAILS:
        - missing schema resource
        - invalid JSON
        - wrong $schema dialect
        - wrong $id
        - invalid schema (check_schema)
        """
        try:
            schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
            schema_path = schema_pkg.joinpath(filename)
            data = schema_path.read_text(encoding="utf-8")
            schema = json.loads(data)
        except Exception as exc:
            raise RuntimeError(
                f"Failed to load advisory schema resource: {filename}"
            ) from exc
    
        if not isinstance(schema, dict):
            raise RuntimeError(f"Invalid schema resource (not an object): {filename}")
    
        # Enforce draft dialect
        schema_dialect = schema.get("$schema")
        if schema_dialect != _EXPECTED_DRAFT_2020_12:
            raise RuntimeError(
                f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
            )
    
        # Enforce stable schema identity
        expected_id = _EXPECTED_SCHEMA_IDS.get(filename)
        if expected_id is not None:
            actual_id = schema.get("$id")
            if actual_id != expected_id:
>               raise RuntimeError(
                    f"Schema $id mismatch for {filename}: expected {expected_id!r}, got {actual_id!r}"
                )
E               RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/RetrievalSetSchema_1.json', got 'https://aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json'

src/aletheia_forensis/advisory/load.py:81: RuntimeError
____________________________________ test_excerpt_hash_must_be_valid_blake3_hex ____________________________________

    def test_excerpt_hash_must_be_valid_blake3_hex():
>       schema = load_retrieval_set_schema_v1()
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/advisory/tests/test_retrieval_set.py:65: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/advisory/load.py:37: in load_retrieval_set_schema_v1
    return _load_schema_json("RetrievalSetSchema_1.json")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

filename = 'RetrievalSetSchema_1.json'

    def _load_schema_json(filename: str) -> Dict[str, Any]:
        """
        Load a schema JSON from src/aletheia_forensis/advisory/schemas/.
    
        Uses package resources so it works the same in:
        - editable installs
        - wheels
        - tests
    
        HARD FAILS:
        - missing schema resource
        - invalid JSON
        - wrong $schema dialect
        - wrong $id
        - invalid schema (check_schema)
        """
        try:
            schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
            schema_path = schema_pkg.joinpath(filename)
            data = schema_path.read_text(encoding="utf-8")
            schema = json.loads(data)
        except Exception as exc:
            raise RuntimeError(
                f"Failed to load advisory schema resource: {filename}"
            ) from exc
    
        if not isinstance(schema, dict):
            raise RuntimeError(f"Invalid schema resource (not an object): {filename}")
    
        # Enforce draft dialect
        schema_dialect = schema.get("$schema")
        if schema_dialect != _EXPECTED_DRAFT_2020_12:
            raise RuntimeError(
                f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
            )
    
        # Enforce stable schema identity
        expected_id = _EXPECTED_SCHEMA_IDS.get(filename)
        if expected_id is not None:
            actual_id = schema.get("$id")
            if actual_id != expected_id:
>               raise RuntimeError(
                    f"Schema $id mismatch for {filename}: expected {expected_id!r}, got {actual_id!r}"
                )
E               RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/RetrievalSetSchema_1.json', got 'https://aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json'

src/aletheia_forensis/advisory/load.py:81: RuntimeError
_____________________________________ test_excerpt_hash_must_bind_excerpt_text _____________________________________

    def test_excerpt_hash_must_bind_excerpt_text():
>       schema = load_retrieval_set_schema_v1()
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/advisory/tests/test_retrieval_set.py:74: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/advisory/load.py:37: in load_retrieval_set_schema_v1
    return _load_schema_json("RetrievalSetSchema_1.json")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

filename = 'RetrievalSetSchema_1.json'

    def _load_schema_json(filename: str) -> Dict[str, Any]:
        """
        Load a schema JSON from src/aletheia_forensis/advisory/schemas/.
    
        Uses package resources so it works the same in:
        - editable installs
        - wheels
        - tests
    
        HARD FAILS:
        - missing schema resource
        - invalid JSON
        - wrong $schema dialect
        - wrong $id
        - invalid schema (check_schema)
        """
        try:
            schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
            schema_path = schema_pkg.joinpath(filename)
            data = schema_path.read_text(encoding="utf-8")
            schema = json.loads(data)
        except Exception as exc:
            raise RuntimeError(
                f"Failed to load advisory schema resource: {filename}"
            ) from exc
    
        if not isinstance(schema, dict):
            raise RuntimeError(f"Invalid schema resource (not an object): {filename}")
    
        # Enforce draft dialect
        schema_dialect = schema.get("$schema")
        if schema_dialect != _EXPECTED_DRAFT_2020_12:
            raise RuntimeError(
                f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
            )
    
        # Enforce stable schema identity
        expected_id = _EXPECTED_SCHEMA_IDS.get(filename)
        if expected_id is not None:
            actual_id = schema.get("$id")
            if actual_id != expected_id:
>               raise RuntimeError(
                    f"Schema $id mismatch for {filename}: expected {expected_id!r}, got {actual_id!r}"
                )
E               RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/RetrievalSetSchema_1.json', got 'https://aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json'

src/aletheia_forensis/advisory/load.py:81: RuntimeError
_______________________________________ test_duplicate_source_ids_hard_fail ________________________________________

    def test_duplicate_source_ids_hard_fail():
>       schema = load_retrieval_set_schema_v1()
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/advisory/tests/test_retrieval_set.py:83: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/advisory/load.py:37: in load_retrieval_set_schema_v1
    return _load_schema_json("RetrievalSetSchema_1.json")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

filename = 'RetrievalSetSchema_1.json'

    def _load_schema_json(filename: str) -> Dict[str, Any]:
        """
        Load a schema JSON from src/aletheia_forensis/advisory/schemas/.
    
        Uses package resources so it works the same in:
        - editable installs
        - wheels
        - tests
    
        HARD FAILS:
        - missing schema resource
        - invalid JSON
        - wrong $schema dialect
        - wrong $id
        - invalid schema (check_schema)
        """
        try:
            schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
            schema_path = schema_pkg.joinpath(filename)
            data = schema_path.read_text(encoding="utf-8")
            schema = json.loads(data)
        except Exception as exc:
            raise RuntimeError(
                f"Failed to load advisory schema resource: {filename}"
            ) from exc
    
        if not isinstance(schema, dict):
            raise RuntimeError(f"Invalid schema resource (not an object): {filename}")
    
        # Enforce draft dialect
        schema_dialect = schema.get("$schema")
        if schema_dialect != _EXPECTED_DRAFT_2020_12:
            raise RuntimeError(
                f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
            )
    
        # Enforce stable schema identity
        expected_id = _EXPECTED_SCHEMA_IDS.get(filename)
        if expected_id is not None:
            actual_id = schema.get("$id")
            if actual_id != expected_id:
>               raise RuntimeError(
                    f"Schema $id mismatch for {filename}: expected {expected_id!r}, got {actual_id!r}"
                )
E               RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/RetrievalSetSchema_1.json', got 'https://aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json'

src/aletheia_forensis/advisory/load.py:81: RuntimeError
_______________________________________ test_missing_excerpt_text_hard_fails _______________________________________

    def test_missing_excerpt_text_hard_fails():
>       schema = load_retrieval_set_schema_v1()
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/advisory/tests/test_retrieval_set.py:99: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/advisory/load.py:37: in load_retrieval_set_schema_v1
    return _load_schema_json("RetrievalSetSchema_1.json")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

filename = 'RetrievalSetSchema_1.json'

    def _load_schema_json(filename: str) -> Dict[str, Any]:
        """
        Load a schema JSON from src/aletheia_forensis/advisory/schemas/.
    
        Uses package resources so it works the same in:
        - editable installs
        - wheels
        - tests
    
        HARD FAILS:
        - missing schema resource
        - invalid JSON
        - wrong $schema dialect
        - wrong $id
        - invalid schema (check_schema)
        """
        try:
            schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
            schema_path = schema_pkg.joinpath(filename)
            data = schema_path.read_text(encoding="utf-8")
            schema = json.loads(data)
        except Exception as exc:
            raise RuntimeError(
                f"Failed to load advisory schema resource: {filename}"
            ) from exc
    
        if not isinstance(schema, dict):
            raise RuntimeError(f"Invalid schema resource (not an object): {filename}")
    
        # Enforce draft dialect
        schema_dialect = schema.get("$schema")
        if schema_dialect != _EXPECTED_DRAFT_2020_12:
            raise RuntimeError(
                f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
            )
    
        # Enforce stable schema identity
        expected_id = _EXPECTED_SCHEMA_IDS.get(filename)
        if expected_id is not None:
            actual_id = schema.get("$id")
            if actual_id != expected_id:
>               raise RuntimeError(
                    f"Schema $id mismatch for {filename}: expected {expected_id!r}, got {actual_id!r}"
                )
E               RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/RetrievalSetSchema_1.json', got 'https://aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json'

src/aletheia_forensis/advisory/load.py:81: RuntimeError
_______________________________________ test_missing_excerpt_hash_hard_fails _______________________________________

    def test_missing_excerpt_hash_hard_fails():
>       schema = load_retrieval_set_schema_v1()
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/advisory/tests/test_retrieval_set.py:109: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/advisory/load.py:37: in load_retrieval_set_schema_v1
    return _load_schema_json("RetrievalSetSchema_1.json")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

filename = 'RetrievalSetSchema_1.json'

    def _load_schema_json(filename: str) -> Dict[str, Any]:
        """
        Load a schema JSON from src/aletheia_forensis/advisory/schemas/.
    
        Uses package resources so it works the same in:
        - editable installs
        - wheels
        - tests
    
        HARD FAILS:
        - missing schema resource
        - invalid JSON
        - wrong $schema dialect
        - wrong $id
        - invalid schema (check_schema)
        """
        try:
            schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
            schema_path = schema_pkg.joinpath(filename)
            data = schema_path.read_text(encoding="utf-8")
            schema = json.loads(data)
        except Exception as exc:
            raise RuntimeError(
                f"Failed to load advisory schema resource: {filename}"
            ) from exc
    
        if not isinstance(schema, dict):
            raise RuntimeError(f"Invalid schema resource (not an object): {filename}")
    
        # Enforce draft dialect
        schema_dialect = schema.get("$schema")
        if schema_dialect != _EXPECTED_DRAFT_2020_12:
            raise RuntimeError(
                f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
            )
    
        # Enforce stable schema identity
        expected_id = _EXPECTED_SCHEMA_IDS.get(filename)
        if expected_id is not None:
            actual_id = schema.get("$id")
            if actual_id != expected_id:
>               raise RuntimeError(
                    f"Schema $id mismatch for {filename}: expected {expected_id!r}, got {actual_id!r}"
                )
E               RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/RetrievalSetSchema_1.json', got 'https://aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json'

src/aletheia_forensis/advisory/load.py:81: RuntimeError
_________________________________________ test_schema_violation_hard_fails _________________________________________

    def test_schema_violation_hard_fails():
>       schema = load_retrieval_set_schema_v1()
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/advisory/tests/test_retrieval_set.py:119: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/advisory/load.py:37: in load_retrieval_set_schema_v1
    return _load_schema_json("RetrievalSetSchema_1.json")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

filename = 'RetrievalSetSchema_1.json'

    def _load_schema_json(filename: str) -> Dict[str, Any]:
        """
        Load a schema JSON from src/aletheia_forensis/advisory/schemas/.
    
        Uses package resources so it works the same in:
        - editable installs
        - wheels
        - tests
    
        HARD FAILS:
        - missing schema resource
        - invalid JSON
        - wrong $schema dialect
        - wrong $id
        - invalid schema (check_schema)
        """
        try:
            schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
            schema_path = schema_pkg.joinpath(filename)
            data = schema_path.read_text(encoding="utf-8")
            schema = json.loads(data)
        except Exception as exc:
            raise RuntimeError(
                f"Failed to load advisory schema resource: {filename}"
            ) from exc
    
        if not isinstance(schema, dict):
            raise RuntimeError(f"Invalid schema resource (not an object): {filename}")
    
        # Enforce draft dialect
        schema_dialect = schema.get("$schema")
        if schema_dialect != _EXPECTED_DRAFT_2020_12:
            raise RuntimeError(
                f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
            )
    
        # Enforce stable schema identity
        expected_id = _EXPECTED_SCHEMA_IDS.get(filename)
        if expected_id is not None:
            actual_id = schema.get("$id")
            if actual_id != expected_id:
>               raise RuntimeError(
                    f"Schema $id mismatch for {filename}: expected {expected_id!r}, got {actual_id!r}"
                )
E               RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/RetrievalSetSchema_1.json', got 'https://aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json'

src/aletheia_forensis/advisory/load.py:81: RuntimeError
____________________________ test_expected_retrieval_set_id_binding_mismatch_hard_fails ____________________________

    def test_expected_retrieval_set_id_binding_mismatch_hard_fails():
>       schema = load_retrieval_set_schema_v1()
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/advisory/tests/test_retrieval_set.py:128: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/advisory/load.py:37: in load_retrieval_set_schema_v1
    return _load_schema_json("RetrievalSetSchema_1.json")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

filename = 'RetrievalSetSchema_1.json'

    def _load_schema_json(filename: str) -> Dict[str, Any]:
        """
        Load a schema JSON from src/aletheia_forensis/advisory/schemas/.
    
        Uses package resources so it works the same in:
        - editable installs
        - wheels
        - tests
    
        HARD FAILS:
        - missing schema resource
        - invalid JSON
        - wrong $schema dialect
        - wrong $id
        - invalid schema (check_schema)
        """
        try:
            schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
            schema_path = schema_pkg.joinpath(filename)
            data = schema_path.read_text(encoding="utf-8")
            schema = json.loads(data)
        except Exception as exc:
            raise RuntimeError(
                f"Failed to load advisory schema resource: {filename}"
            ) from exc
    
        if not isinstance(schema, dict):
            raise RuntimeError(f"Invalid schema resource (not an object): {filename}")
    
        # Enforce draft dialect
        schema_dialect = schema.get("$schema")
        if schema_dialect != _EXPECTED_DRAFT_2020_12:
            raise RuntimeError(
                f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
            )
    
        # Enforce stable schema identity
        expected_id = _EXPECTED_SCHEMA_IDS.get(filename)
        if expected_id is not None:
            actual_id = schema.get("$id")
            if actual_id != expected_id:
>               raise RuntimeError(
                    f"Schema $id mismatch for {filename}: expected {expected_id!r}, got {actual_id!r}"
                )
E               RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/RetrievalSetSchema_1.json', got 'https://aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json'

src/aletheia_forensis/advisory/load.py:81: RuntimeError
__________________________________ test_expected_retrieval_set_id_binding_success __________________________________

    def test_expected_retrieval_set_id_binding_success():
>       schema = load_retrieval_set_schema_v1()
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/advisory/tests/test_retrieval_set.py:141: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/advisory/load.py:37: in load_retrieval_set_schema_v1
    return _load_schema_json("RetrievalSetSchema_1.json")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

filename = 'RetrievalSetSchema_1.json'

    def _load_schema_json(filename: str) -> Dict[str, Any]:
        """
        Load a schema JSON from src/aletheia_forensis/advisory/schemas/.
    
        Uses package resources so it works the same in:
        - editable installs
        - wheels
        - tests
    
        HARD FAILS:
        - missing schema resource
        - invalid JSON
        - wrong $schema dialect
        - wrong $id
        - invalid schema (check_schema)
        """
        try:
            schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
            schema_path = schema_pkg.joinpath(filename)
            data = schema_path.read_text(encoding="utf-8")
            schema = json.loads(data)
        except Exception as exc:
            raise RuntimeError(
                f"Failed to load advisory schema resource: {filename}"
            ) from exc
    
        if not isinstance(schema, dict):
            raise RuntimeError(f"Invalid schema resource (not an object): {filename}")
    
        # Enforce draft dialect
        schema_dialect = schema.get("$schema")
        if schema_dialect != _EXPECTED_DRAFT_2020_12:
            raise RuntimeError(
                f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
            )
    
        # Enforce stable schema identity
        expected_id = _EXPECTED_SCHEMA_IDS.get(filename)
        if expected_id is not None:
            actual_id = schema.get("$id")
            if actual_id != expected_id:
>               raise RuntimeError(
                    f"Schema $id mismatch for {filename}: expected {expected_id!r}, got {actual_id!r}"
                )
E               RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/RetrievalSetSchema_1.json', got 'https://aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json'

src/aletheia_forensis/advisory/load.py:81: RuntimeError
_________________________________ test_run_library_with_advisory_is_formally_inert _________________________________

    def test_run_library_with_advisory_is_formally_inert():
        evaluated_claims = [
            _claim(cid="c1", outcome=ClaimOutcome.TRUE),
        ]
        evaluated_claims_before = copy.deepcopy(evaluated_claims)
    
        # Advisory OFF
        out_off = run_library_with_advisory(
            evaluated_claims=evaluated_claims,
            all_claim_ids=["c1"],
            evidence_snapshot_id="e1",
            policy_snapshot_id="p1",
            stop_state="UNKNOWN",
            determinism_envelope=_advisory_determinism_dict(),
            advisory_enabled=False,
        )
    
        # Advisory ON
>       out_on = run_library_with_advisory(
            evaluated_claims=evaluated_claims,
            all_claim_ids=["c1"],
            evidence_snapshot_id="e1",
            policy_snapshot_id="p1",
            stop_state="UNKNOWN",
            determinism_envelope=_advisory_determinism_dict(),
            advisory_enabled=True,
        )

src/aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py:84: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/advisory/post_run.py:86: in run_library_with_advisory
    advisory_packet = maybe_run_advisory(
src/aletheia_forensis/advisory/runner.py:46: in maybe_run_advisory
    schema = load_advisory_packet_schema_v1()
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/aletheia_forensis/advisory/load.py:33: in load_advisory_packet_schema_v1
    return _load_schema_json("AdvisoryPacketSchema_1.json")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

filename = 'AdvisoryPacketSchema_1.json'

    def _load_schema_json(filename: str) -> Dict[str, Any]:
        """
        Load a schema JSON from src/aletheia_forensis/advisory/schemas/.
    
        Uses package resources so it works the same in:
        - editable installs
        - wheels
        - tests
    
        HARD FAILS:
        - missing schema resource
        - invalid JSON
        - wrong $schema dialect
        - wrong $id
        - invalid schema (check_schema)
        """
        try:
            schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
            schema_path = schema_pkg.joinpath(filename)
            data = schema_path.read_text(encoding="utf-8")
            schema = json.loads(data)
        except Exception as exc:
            raise RuntimeError(
                f"Failed to load advisory schema resource: {filename}"
            ) from exc
    
        if not isinstance(schema, dict):
            raise RuntimeError(f"Invalid schema resource (not an object): {filename}")
    
        # Enforce draft dialect
        schema_dialect = schema.get("$schema")
        if schema_dialect != _EXPECTED_DRAFT_2020_12:
            raise RuntimeError(
                f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
            )
    
        # Enforce stable schema identity
        expected_id = _EXPECTED_SCHEMA_IDS.get(filename)
        if expected_id is not None:
            actual_id = schema.get("$id")
            if actual_id != expected_id:
>               raise RuntimeError(
                    f"Schema $id mismatch for {filename}: expected {expected_id!r}, got {actual_id!r}"
                )
E               RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory/AdvisoryPacketSchema_1.json', got 'https://aletheia-forensis/schemas/advisory/AdvisoryPacketSchema_1.json'

src/aletheia_forensis/advisory/load.py:81: RuntimeError
_________________ test_run_library_with_advisory_packet_id_is_deterministic_given_identical_inputs _________________

    def test_run_library_with_advisory_packet_id_is_deterministic_given_identical_inputs():
        evaluated_claims = [
            _claim(cid="c1", outcome=ClaimOutcome.TRUE),
        ]
    
>       out1 = run_library_with_advisory(
            evaluated_claims=evaluated_claims,
            all_claim_ids=["c1"],
            evidence_snapshot_id="e1",
            policy_snapshot_id="p1",
            stop_state="UNKNOWN",
            determinism_envelope=_advisory_determinism_dict(),
            advisory_enabled=True,
        )

src/aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py:110: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/advisory/post_run.py:86: in run_library_with_advisory
    advisory_packet = maybe_run_advisory(
src/aletheia_forensis/advisory/runner.py:46: in maybe_run_advisory
    schema = load_advisory_packet_schema_v1()
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/aletheia_forensis/advisory/load.py:33: in load_advisory_packet_schema_v1
    return _load_schema_json("AdvisoryPacketSchema_1.json")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

filename = 'AdvisoryPacketSchema_1.json'

    def _load_schema_json(filename: str) -> Dict[str, Any]:
        """
        Load a schema JSON from src/aletheia_forensis/advisory/schemas/.
    
        Uses package resources so it works the same in:
        - editable installs
        - wheels
        - tests
    
        HARD FAILS:
        - missing schema resource
        - invalid JSON
        - wrong $schema dialect
        - wrong $id
        - invalid schema (check_schema)
        """
        try:
            schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
            schema_path = schema_pkg.joinpath(filename)
            data = schema_path.read_text(encoding="utf-8")
            schema = json.loads(data)
        except Exception as exc:
            raise RuntimeError(
                f"Failed to load advisory schema resource: {filename}"
            ) from exc
    
        if not isinstance(schema, dict):
            raise RuntimeError(f"Invalid schema resource (not an object): {filename}")
    
        # Enforce draft dialect
        schema_dialect = schema.get("$schema")
        if schema_dialect != _EXPECTED_DRAFT_2020_12:
            raise RuntimeError(
                f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
            )
    
        # Enforce stable schema identity
        expected_id = _EXPECTED_SCHEMA_IDS.get(filename)
        if expected_id is not None:
            actual_id = schema.get("$id")
            if actual_id != expected_id:
>               raise RuntimeError(
                    f"Schema $id mismatch for {filename}: expected {expected_id!r}, got {actual_id!r}"
                )
E               RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory/AdvisoryPacketSchema_1.json', got 'https://aletheia-forensis/schemas/advisory/AdvisoryPacketSchema_1.json'

src/aletheia_forensis/advisory/load.py:81: RuntimeError
______________________________ test_advisory_packet_schema_loads_and_is_draft_2020_12 ______________________________

    def test_advisory_packet_schema_loads_and_is_draft_2020_12():
>       schema = load_advisory_packet_schema_v1()
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/advisory/tests/test_schema_load.py:13: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/advisory/load.py:33: in load_advisory_packet_schema_v1
    return _load_schema_json("AdvisoryPacketSchema_1.json")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

filename = 'AdvisoryPacketSchema_1.json'

    def _load_schema_json(filename: str) -> Dict[str, Any]:
        """
        Load a schema JSON from src/aletheia_forensis/advisory/schemas/.
    
        Uses package resources so it works the same in:
        - editable installs
        - wheels
        - tests
    
        HARD FAILS:
        - missing schema resource
        - invalid JSON
        - wrong $schema dialect
        - wrong $id
        - invalid schema (check_schema)
        """
        try:
            schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
            schema_path = schema_pkg.joinpath(filename)
            data = schema_path.read_text(encoding="utf-8")
            schema = json.loads(data)
        except Exception as exc:
            raise RuntimeError(
                f"Failed to load advisory schema resource: {filename}"
            ) from exc
    
        if not isinstance(schema, dict):
            raise RuntimeError(f"Invalid schema resource (not an object): {filename}")
    
        # Enforce draft dialect
        schema_dialect = schema.get("$schema")
        if schema_dialect != _EXPECTED_DRAFT_2020_12:
            raise RuntimeError(
                f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
            )
    
        # Enforce stable schema identity
        expected_id = _EXPECTED_SCHEMA_IDS.get(filename)
        if expected_id is not None:
            actual_id = schema.get("$id")
            if actual_id != expected_id:
>               raise RuntimeError(
                    f"Schema $id mismatch for {filename}: expected {expected_id!r}, got {actual_id!r}"
                )
E               RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory/AdvisoryPacketSchema_1.json', got 'https://aletheia-forensis/schemas/advisory/AdvisoryPacketSchema_1.json'

src/aletheia_forensis/advisory/load.py:81: RuntimeError
_______________________________ test_retrieval_set_schema_loads_and_is_draft_2020_12 _______________________________

    def test_retrieval_set_schema_loads_and_is_draft_2020_12():
>       schema = load_retrieval_set_schema_v1()
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/advisory/tests/test_schema_load.py:23: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/advisory/load.py:37: in load_retrieval_set_schema_v1
    return _load_schema_json("RetrievalSetSchema_1.json")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

filename = 'RetrievalSetSchema_1.json'

    def _load_schema_json(filename: str) -> Dict[str, Any]:
        """
        Load a schema JSON from src/aletheia_forensis/advisory/schemas/.
    
        Uses package resources so it works the same in:
        - editable installs
        - wheels
        - tests
    
        HARD FAILS:
        - missing schema resource
        - invalid JSON
        - wrong $schema dialect
        - wrong $id
        - invalid schema (check_schema)
        """
        try:
            schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
            schema_path = schema_pkg.joinpath(filename)
            data = schema_path.read_text(encoding="utf-8")
            schema = json.loads(data)
        except Exception as exc:
            raise RuntimeError(
                f"Failed to load advisory schema resource: {filename}"
            ) from exc
    
        if not isinstance(schema, dict):
            raise RuntimeError(f"Invalid schema resource (not an object): {filename}")
    
        # Enforce draft dialect
        schema_dialect = schema.get("$schema")
        if schema_dialect != _EXPECTED_DRAFT_2020_12:
            raise RuntimeError(
                f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
            )
    
        # Enforce stable schema identity
        expected_id = _EXPECTED_SCHEMA_IDS.get(filename)
        if expected_id is not None:
            actual_id = schema.get("$id")
            if actual_id != expected_id:
>               raise RuntimeError(
                    f"Schema $id mismatch for {filename}: expected {expected_id!r}, got {actual_id!r}"
                )
E               RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/RetrievalSetSchema_1.json', got 'https://aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json'

src/aletheia_forensis/advisory/load.py:81: RuntimeError
________________________________________ test_schemas_are_distinct_objects _________________________________________

    def test_schemas_are_distinct_objects():
>       a = load_advisory_packet_schema_v1()
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/advisory/tests/test_schema_load.py:32: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/advisory/load.py:33: in load_advisory_packet_schema_v1
    return _load_schema_json("AdvisoryPacketSchema_1.json")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

filename = 'AdvisoryPacketSchema_1.json'

    def _load_schema_json(filename: str) -> Dict[str, Any]:
        """
        Load a schema JSON from src/aletheia_forensis/advisory/schemas/.
    
        Uses package resources so it works the same in:
        - editable installs
        - wheels
        - tests
    
        HARD FAILS:
        - missing schema resource
        - invalid JSON
        - wrong $schema dialect
        - wrong $id
        - invalid schema (check_schema)
        """
        try:
            schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
            schema_path = schema_pkg.joinpath(filename)
            data = schema_path.read_text(encoding="utf-8")
            schema = json.loads(data)
        except Exception as exc:
            raise RuntimeError(
                f"Failed to load advisory schema resource: {filename}"
            ) from exc
    
        if not isinstance(schema, dict):
            raise RuntimeError(f"Invalid schema resource (not an object): {filename}")
    
        # Enforce draft dialect
        schema_dialect = schema.get("$schema")
        if schema_dialect != _EXPECTED_DRAFT_2020_12:
            raise RuntimeError(
                f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
            )
    
        # Enforce stable schema identity
        expected_id = _EXPECTED_SCHEMA_IDS.get(filename)
        if expected_id is not None:
            actual_id = schema.get("$id")
            if actual_id != expected_id:
>               raise RuntimeError(
                    f"Schema $id mismatch for {filename}: expected {expected_id!r}, got {actual_id!r}"
                )
E               RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory/AdvisoryPacketSchema_1.json', got 'https://aletheia-forensis/schemas/advisory/AdvisoryPacketSchema_1.json'

src/aletheia_forensis/advisory/load.py:81: RuntimeError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/advisory/tests/test_advisory_validation.py::test_determinism_envelope_snapshot_mismatch_hard_fails - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_advisory_validation.py::test_determinism_envelope_snapshot_match_allows_build - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_advisory_validation.py::test_conflict_requires_halt_conflict - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_advisory_validation.py::test_forbidden_fields_are_structurally_blocked_by_schema - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_advisory_validation.py::test_retrieval_set_ids_require_correct_determinism_binding - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_cli.py::test_cli_validate_and_render - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_cli.py::test_cli_requires_retrieval_set_mapping_when_referenced - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_cli.py::test_cli_packet_rejects_utf8_bom - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_cli.py::test_cli_packet_rejects_trailing_garbage - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_cli.py::test_cli_packet_rejects_invalid_utf8 - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_cli.py::test_cli_packet_rejects_oversized_file - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_cli.py::test_cli_retrieval_map_rejects_directory - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_cli.py::test_cli_retrieval_map_rejects_missing_file - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_cli.py::test_cli_retrieval_map_rejects_symlink - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_cli.py::test_cli_validate_success_output_is_exact - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_cli.py::test_cli_render_success_writes_no_stderr - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_cli.py::test_cli_failure_emits_single_line_invalid_format[<lambda>] - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_cli.py::test_cli_failure_format_for_missing_retrieval_map - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_inertness.py::test_advisory_enabled_produces_packet_and_does_not_mutate_state - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_language_guard.py::test_most_likely_language_is_forbidden - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_language_guard.py::test_neutral_language_is_allowed - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_non_consumption.py::test_advisory_enabled_produces_packet_and_does_not_mutate_state - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py::test_empty_retrieval_set_ids_requires_none_binding - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py::test_empty_retrieval_set_ids_accepts_none_binding - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py::test_non_empty_retrieval_set_ids_requires_correct_binding_hash - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py::test_non_empty_retrieval_set_ids_accepts_correct_binding_hash - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py::test_binding_is_order_sensitive_and_enforced - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_retrieval_set.py::test_invalid_source_reference_hard_fails - RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/R...
FAILED src/aletheia_forensis/advisory/tests/test_retrieval_set.py::test_excerpt_hash_must_be_valid_blake3_hex - RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/R...
FAILED src/aletheia_forensis/advisory/tests/test_retrieval_set.py::test_excerpt_hash_must_bind_excerpt_text - RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/R...
FAILED src/aletheia_forensis/advisory/tests/test_retrieval_set.py::test_duplicate_source_ids_hard_fail - RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/R...
FAILED src/aletheia_forensis/advisory/tests/test_retrieval_set.py::test_missing_excerpt_text_hard_fails - RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/R...
FAILED src/aletheia_forensis/advisory/tests/test_retrieval_set.py::test_missing_excerpt_hash_hard_fails - RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/R...
FAILED src/aletheia_forensis/advisory/tests/test_retrieval_set.py::test_schema_violation_hard_fails - RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/R...
FAILED src/aletheia_forensis/advisory/tests/test_retrieval_set.py::test_expected_retrieval_set_id_binding_mismatch_hard_fails - RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/R...
FAILED src/aletheia_forensis/advisory/tests/test_retrieval_set.py::test_expected_retrieval_set_id_binding_success - RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/R...
FAILED src/aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py::test_run_library_with_advisory_is_formally_inert - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py::test_run_library_with_advisory_packet_id_is_deterministic_given_identical_inputs - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_schema_load.py::test_advisory_packet_schema_loads_and_is_draft_2020_12 - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
FAILED src/aletheia_forensis/advisory/tests/test_schema_load.py::test_retrieval_set_schema_loads_and_is_draft_2020_12 - RuntimeError: Schema $id mismatch for RetrievalSetSchema_1.json: expected 'https://aletheia_forensis/advisory/R...
FAILED src/aletheia_forensis/advisory/tests/test_schema_load.py::test_schemas_are_distinct_objects - RuntimeError: Schema $id mismatch for AdvisoryPacketSchema_1.json: expected 'https://aletheia_forensis/advisory...
(1)(deck@steamdeck aletheia-forensis)$ 

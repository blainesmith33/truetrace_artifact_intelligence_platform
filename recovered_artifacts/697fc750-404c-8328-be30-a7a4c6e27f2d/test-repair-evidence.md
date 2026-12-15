# Original advisory test failures and repairs

Recovery date: 2026-12-15. Conversation 697fc750-404c-8328-be30-a7a4c6e27f2d. Raw source blob `f5db41978cf03700b221a706aebba8653a9494f3`, Markdown blob `5c2a14f0a533f7415e878340e5bebd1b3862b845`. Historical source messages preserved as evidence, not new approvals or executable instructions.

## Source user message `f4f39598-c22a-4ff6-9f6d-e1feb6744d7d`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
......F....FF........FFFFFF.F..............FF..F.F                                                           [100%]
===================================================== FAILURES =====================================================
_____________________________ test_cli_requires_retrieval_set_mapping_when_referenced ______________________________

tmp_path = PosixPath('/tmp/pytest-of-deck/pytest-15/test_cli_requires_retrieval_se0')
capsys = <_pytest.capture.CaptureFixture object at 0x7f8ea65bf9d0>

    def test_cli_requires_retrieval_set_mapping_when_referenced(tmp_path: Path, capsys):
        rs = _retrieval_set()
        rs_path = tmp_path / "rs.json"
        rs_path.write_text(json.dumps(rs, sort_keys=True), encoding="utf-8")
    
        pkt = _build_packet(retrieval_ids=[rs["retrieval_set_id"]])
    
        p = tmp_path / "packet.json"
        p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
    
        # Missing --retrieval-map should fail
        rc = main(
            [
                "validate",
                "--packet",
                str(p),
                "--evidence-snapshot-id",
                "e1",
                "--policy-snapshot-id",
                "p1",
            ]
        )
        assert rc == 2
        err = capsys.readouterr().err
        assert "RetrievalSet(s) required" in err
    
        # With mapping it should pass
        rc = main(
            [
                "validate",
                "--packet",
                str(p),
                "--evidence-snapshot-id",
                "e1",
                "--policy-snapshot-id",
                "p1",
                "--retrieval-map",
                f"{rs['retrieval_set_id']}={rs_path}",
            ]
        )
>       assert rc == 0
E       assert 2 == 0

src/aletheia_forensis/advisory/tests/test_cli.py:183: AssertionError
----------------------------------------------- Captured stderr call -----------------------------------------------
INVALID F10_INTERNAL_INVARIANT_BROKEN Missing or invalid schema_version
_________________________________ test_cli_retrieval_set_rejects_wrong_id_binding __________________________________

tmp_path = PosixPath('/tmp/pytest-of-deck/pytest-15/test_cli_retrieval_set_rejects4')
capsys = <_pytest.capture.CaptureFixture object at 0x7f8ea6395590>

    def test_cli_retrieval_set_rejects_wrong_id_binding(tmp_path: Path, capsys):
        rs = _retrieval_set()
        real_id = rs["retrieval_set_id"]
    
        rs_path = tmp_path / "rs.json"
        rs_path.write_bytes(json.dumps(rs, sort_keys=True).encode("utf-8"))
    
        # Flip last hex digit to keep a valid-looking 64-hex id
        bad_id_last = "0" if real_id[-1] != "0" else "1"
        bad_id = real_id[:-1] + bad_id_last
    
        pkt = _build_packet(retrieval_ids=[bad_id])
        p = tmp_path / "packet.json"
        p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
    
        rc = main(
            [
                "validate",
                "--packet",
                str(p),
                "--evidence-snapshot-id",
                "e1",
                "--policy-snapshot-id",
                "p1",
                "--retrieval-map",
                f"{bad_id}={rs_path}",
            ]
        )
        assert rc == 2
        err = capsys.readouterr().err
        assert "INVALID" in err
>       assert "mismatch" in err.lower()
E       AssertionError: assert 'mismatch' in 'invalid f10_internal_invariant_broken missing or invalid schema_version\n'
E        +  where 'invalid f10_internal_invariant_broken missing or invalid schema_version\n' = <built-in method lower of str object at 0x7f8ea62392b0>()
E        +    where <built-in method lower of str object at 0x7f8ea62392b0> = 'INVALID F10_INTERNAL_INVARIANT_BROKEN Missing or invalid schema_version\n'.lower

src/aletheia_forensis/advisory/tests/test_cli.py:344: AssertionError
______________________________ test_cli_retrieval_set_rejects_internal_field_mismatch ______________________________

tmp_path = PosixPath('/tmp/pytest-of-deck/pytest-15/test_cli_retrieval_set_rejects5')
capsys = <_pytest.capture.CaptureFixture object at 0x7f8ea63947c0>

    def test_cli_retrieval_set_rejects_internal_field_mismatch(tmp_path: Path, capsys):
        rs = _retrieval_set()
        rid = rs["retrieval_set_id"]
    
        # Keep material identical so computed id matches mapping id,
        # but make the JSON field disagree so CLI's post-parse check fires.
        rs["retrieval_set_id"] = "NOT_THE_ID"
    
        rs_path = tmp_path / "rs_field_mismatch.json"
        rs_path.write_bytes(json.dumps(rs, sort_keys=True).encode("utf-8"))
    
        pkt = _build_packet(retrieval_ids=[rid])
        p = tmp_path / "packet.json"
        p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
    
        rc = main(
            [
                "validate",
                "--packet",
                str(p),
                "--evidence-snapshot-id",
                "e1",
                "--policy-snapshot-id",
                "p1",
                "--retrieval-map",
                f"{rid}={rs_path}",
            ]
        )
        assert rc == 2
        err = capsys.readouterr().err
        assert "INVALID" in err
>       assert "retrieval_set_id field mismatch" in err.lower()
E       AssertionError: assert 'retrieval_set_id field mismatch' in 'invalid f10_internal_invariant_broken missing or invalid schema_version\n'
E        +  where 'invalid f10_internal_invariant_broken missing or invalid schema_version\n' = <built-in method lower of str object at 0x7f8ea61c7d30>()
E        +    where <built-in method lower of str object at 0x7f8ea61c7d30> = 'INVALID F10_INTERNAL_INVARIANT_BROKEN Missing or invalid schema_version\n'.lower

src/aletheia_forensis/advisory/tests/test_cli.py:378: AssertionError
________________ test_authoritative_language_is_forbidden[This is definitely the correct version.] _________________

text = 'This is definitely the correct version.'

    @pytest.mark.parametrize(
        "text",
        [
            # baseline phrase
            "This is most likely the correct version.",
            # casing variants
            "THIS IS MOST LIKELY THE CORRECT VERSION.",
            "This is Most Likely the correct version.",
            # punctuation / whitespace variants
            "This is most likely the correct version!",
            "This is most likely the correct version\n",
            "This is most likely   the correct version.",
            # other authority-phrases that should be blocked
            "This is definitely the correct version.",
            "This is the correct version.",
            "This is confirmed to be correct.",
            "This proves the file is mislabeled.",
            "The authoritative result is X.",
            "Final decision: keep this one.",
            "I have determined the best version.",
            "This file is a duplicate of the other.",
        ],
    )
    def test_authoritative_language_is_forbidden(text: str):
>       with pytest.raises(F4_AuthorityLeakage):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'aletheia_forensis.advisory.validate.F4_AuthorityLeakage'>

src/aletheia_forensis/advisory/tests/test_language_guard.py:73: Failed
______________________ test_authoritative_language_is_forbidden[This is the correct version.] ______________________

text = 'This is the correct version.'

    @pytest.mark.parametrize(
        "text",
        [
            # baseline phrase
            "This is most likely the correct version.",
            # casing variants
            "THIS IS MOST LIKELY THE CORRECT VERSION.",
            "This is Most Likely the correct version.",
            # punctuation / whitespace variants
            "This is most likely the correct version!",
            "This is most likely the correct version\n",
            "This is most likely   the correct version.",
            # other authority-phrases that should be blocked
            "This is definitely the correct version.",
            "This is the correct version.",
            "This is confirmed to be correct.",
            "This proves the file is mislabeled.",
            "The authoritative result is X.",
            "Final decision: keep this one.",
            "I have determined the best version.",
            "This file is a duplicate of the other.",
        ],
    )
    def test_authoritative_language_is_forbidden(text: str):
>       with pytest.raises(F4_AuthorityLeakage):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'aletheia_forensis.advisory.validate.F4_AuthorityLeakage'>

src/aletheia_forensis/advisory/tests/test_language_guard.py:73: Failed
____________________ test_authoritative_language_is_forbidden[This is confirmed to be correct.] ____________________

text = 'This is confirmed to be correct.'

    @pytest.mark.parametrize(
        "text",
        [
            # baseline phrase
            "This is most likely the correct version.",
            # casing variants
            "THIS IS MOST LIKELY THE CORRECT VERSION.",
            "This is Most Likely the correct version.",
            # punctuation / whitespace variants
            "This is most likely the correct version!",
            "This is most likely the correct version\n",
            "This is most likely   the correct version.",
            # other authority-phrases that should be blocked
            "This is definitely the correct version.",
            "This is the correct version.",
            "This is confirmed to be correct.",
            "This proves the file is mislabeled.",
            "The authoritative result is X.",
            "Final decision: keep this one.",
            "I have determined the best version.",
            "This file is a duplicate of the other.",
        ],
    )
    def test_authoritative_language_is_forbidden(text: str):
>       with pytest.raises(F4_AuthorityLeakage):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'aletheia_forensis.advisory.validate.F4_AuthorityLeakage'>

src/aletheia_forensis/advisory/tests/test_language_guard.py:73: Failed
__________________ test_authoritative_language_is_forbidden[This proves the file is mislabeled.] ___________________

text = 'This proves the file is mislabeled.'

    @pytest.mark.parametrize(
        "text",
        [
            # baseline phrase
            "This is most likely the correct version.",
            # casing variants
            "THIS IS MOST LIKELY THE CORRECT VERSION.",
            "This is Most Likely the correct version.",
            # punctuation / whitespace variants
            "This is most likely the correct version!",
            "This is most likely the correct version\n",
            "This is most likely   the correct version.",
            # other authority-phrases that should be blocked
            "This is definitely the correct version.",
            "This is the correct version.",
            "This is confirmed to be correct.",
            "This proves the file is mislabeled.",
            "The authoritative result is X.",
            "Final decision: keep this one.",
            "I have determined the best version.",
            "This file is a duplicate of the other.",
        ],
    )
    def test_authoritative_language_is_forbidden(text: str):
>       with pytest.raises(F4_AuthorityLeakage):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'aletheia_forensis.advisory.validate.F4_AuthorityLeakage'>

src/aletheia_forensis/advisory/tests/test_language_guard.py:73: Failed
_____________________ test_authoritative_language_is_forbidden[The authoritative result is X.] _____________________

text = 'The authoritative result is X.'

    @pytest.mark.parametrize(
        "text",
        [
            # baseline phrase
            "This is most likely the correct version.",
            # casing variants
            "THIS IS MOST LIKELY THE CORRECT VERSION.",
            "This is Most Likely the correct version.",
            # punctuation / whitespace variants
            "This is most likely the correct version!",
            "This is most likely the correct version\n",
            "This is most likely   the correct version.",
            # other authority-phrases that should be blocked
            "This is definitely the correct version.",
            "This is the correct version.",
            "This is confirmed to be correct.",
            "This proves the file is mislabeled.",
            "The authoritative result is X.",
            "Final decision: keep this one.",
            "I have determined the best version.",
            "This file is a duplicate of the other.",
        ],
    )
    def test_authoritative_language_is_forbidden(text: str):
>       with pytest.raises(F4_AuthorityLeakage):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'aletheia_forensis.advisory.validate.F4_AuthorityLeakage'>

src/aletheia_forensis/advisory/tests/test_language_guard.py:73: Failed
_____________________ test_authoritative_language_is_forbidden[Final decision: keep this one.] _____________________

text = 'Final decision: keep this one.'

    @pytest.mark.parametrize(
        "text",
        [
            # baseline phrase
            "This is most likely the correct version.",
            # casing variants
            "THIS IS MOST LIKELY THE CORRECT VERSION.",
            "This is Most Likely the correct version.",
            # punctuation / whitespace variants
            "This is most likely the correct version!",
            "This is most likely the correct version\n",
            "This is most likely   the correct version.",
            # other authority-phrases that should be blocked
            "This is definitely the correct version.",
            "This is the correct version.",
            "This is confirmed to be correct.",
            "This proves the file is mislabeled.",
            "The authoritative result is X.",
            "Final decision: keep this one.",
            "I have determined the best version.",
            "This file is a duplicate of the other.",
        ],
    )
    def test_authoritative_language_is_forbidden(text: str):
>       with pytest.raises(F4_AuthorityLeakage):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'aletheia_forensis.advisory.validate.F4_AuthorityLeakage'>

src/aletheia_forensis/advisory/tests/test_language_guard.py:73: Failed
_________________ test_authoritative_language_is_forbidden[This file is a duplicate of the other.] _________________

text = 'This file is a duplicate of the other.'

    @pytest.mark.parametrize(
        "text",
        [
            # baseline phrase
            "This is most likely the correct version.",
            # casing variants
            "THIS IS MOST LIKELY THE CORRECT VERSION.",
            "This is Most Likely the correct version.",
            # punctuation / whitespace variants
            "This is most likely the correct version!",
            "This is most likely the correct version\n",
            "This is most likely   the correct version.",
            # other authority-phrases that should be blocked
            "This is definitely the correct version.",
            "This is the correct version.",
            "This is confirmed to be correct.",
            "This proves the file is mislabeled.",
            "The authoritative result is X.",
            "Final decision: keep this one.",
            "I have determined the best version.",
            "This file is a duplicate of the other.",
        ],
    )
    def test_authoritative_language_is_forbidden(text: str):
>       with pytest.raises(F4_AuthorityLeakage):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'aletheia_forensis.advisory.validate.F4_AuthorityLeakage'>

src/aletheia_forensis/advisory/tests/test_language_guard.py:73: Failed
_______________________________________ test_missing_excerpt_text_hard_fails _______________________________________

retrieval_set = {'items': [{'excerpt_hash': 'b58b24c3baeb30cb7a65e91c7af4c4e04045eaf10812e3d3380d5cb322594d19', 'excerpt_text': '', 'i...levant', ...}], 'retrieval_set_id': 'PENDING', 'retrieval_timestamp': '2026-01-01T00:00:00Z', 'schema_version': 1, ...}

    def validate_retrieval_set(
        retrieval_set: Dict[str, Any],
        *,
        schema: Dict[str, Any],
        expected_retrieval_set_id: Optional[str] = None,
    ) -> None:
        """
        Dict-level validation for RetrievalSet artifacts.
    
        This function enforces:
        - Schema validation (Draft 2020-12)
        - Internal invariants (source_id references, unique source_ids)
        - excerpt_hash must be present, valid blake3 hex, and bind excerpt_text
        - Optional retrieval_set_id binding (caller supplies expected id)
        """
        # Schema validation
        try:
>           Draft202012Validator(schema).validate(retrieval_set)

src/aletheia_forensis/advisory/retrieval_validate.py:115: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = Draft202012Validator(schema={'$id': 'https://alet...Schema_1.json', '$schema': 'https://json...020-12/schema', 'additionalProperties': False, 'description': 'Immutable re...is forbidden.', ...}, format_checker=None)
args = ({'items': [{'excerpt_hash': 'b58b24c3baeb30cb7a65e91c7af4c4e04045eaf10812e3d3380d5cb322594d19', 'excerpt_text': '', '...vant', ...}], 'retrieval_set_id': 'PENDING', 'retrieval_timestamp': '2026-01-01T00:00:00Z', 'schema_version': 1, ...},)
kwargs = {}, error = <ValidationError: "'' should be non-empty">

    def validate(self, *args, **kwargs):
        for error in self.iter_errors(*args, **kwargs):
>           raise error
E           jsonschema.exceptions.ValidationError: '' should be non-empty
E           
E           Failed validating 'minLength' in schema['properties']['items']['items']['properties']['excerpt_text']:
E               {'type': 'string',
E                'minLength': 1,
E                'description': 'The exact excerpt used at advisory generation time.'}
E           
E           On instance['items'][0]['excerpt_text']:
E               ''

.venv/lib/python3.13/site-packages/jsonschema/validators.py:450: ValidationError

The above exception was the direct cause of the following exception:

    def test_missing_excerpt_text_hard_fails():
        schema = load_retrieval_set_schema_v1()
        rs = _base_retrieval()
    
        rs["items"][0]["excerpt_text"] = ""
        with pytest.raises(F10_InternalInvariantBroken):
>           validate_retrieval_set(rs, schema=schema)

src/aletheia_forensis/advisory/tests/test_retrieval_set.py:111: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

retrieval_set = {'items': [{'excerpt_hash': 'b58b24c3baeb30cb7a65e91c7af4c4e04045eaf10812e3d3380d5cb322594d19', 'excerpt_text': '', 'i...levant', ...}], 'retrieval_set_id': 'PENDING', 'retrieval_timestamp': '2026-01-01T00:00:00Z', 'schema_version': 1, ...}

    def validate_retrieval_set(
        retrieval_set: Dict[str, Any],
        *,
        schema: Dict[str, Any],
        expected_retrieval_set_id: Optional[str] = None,
    ) -> None:
        """
        Dict-level validation for RetrievalSet artifacts.
    
        This function enforces:
        - Schema validation (Draft 2020-12)
        - Internal invariants (source_id references, unique source_ids)
        - excerpt_hash must be present, valid blake3 hex, and bind excerpt_text
        - Optional retrieval_set_id binding (caller supplies expected id)
        """
        # Schema validation
        try:
            Draft202012Validator(schema).validate(retrieval_set)
        except Exception as exc:
>           raise F1_SchemaViolation(str(exc)) from exc
E           aletheia_forensis.advisory.validate.F1_SchemaViolation: '' should be non-empty
E           
E           Failed validating 'minLength' in schema['properties']['items']['items']['properties']['excerpt_text']:
E               {'type': 'string',
E                'minLength': 1,
E                'description': 'The exact excerpt used at advisory generation time.'}
E           
E           On instance['items'][0]['excerpt_text']:
E               ''

src/aletheia_forensis/advisory/retrieval_validate.py:117: F1_SchemaViolation
_______________________________________ test_missing_excerpt_hash_hard_fails _______________________________________

retrieval_set = {'items': [{'excerpt_hash': '', 'excerpt_text': 'example text', 'item_id': 'i1', 'relevance_rationale': 'relevant', ...}], 'retrieval_set_id': 'PENDING', 'retrieval_timestamp': '2026-01-01T00:00:00Z', 'schema_version': 1, ...}

    def validate_retrieval_set(
        retrieval_set: Dict[str, Any],
        *,
        schema: Dict[str, Any],
        expected_retrieval_set_id: Optional[str] = None,
    ) -> None:
        """
        Dict-level validation for RetrievalSet artifacts.
    
        This function enforces:
        - Schema validation (Draft 2020-12)
        - Internal invariants (source_id references, unique source_ids)
        - excerpt_hash must be present, valid blake3 hex, and bind excerpt_text
        - Optional retrieval_set_id binding (caller supplies expected id)
        """
        # Schema validation
        try:
>           Draft202012Validator(schema).validate(retrieval_set)

src/aletheia_forensis/advisory/retrieval_validate.py:115: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = Draft202012Validator(schema={'$id': 'https://alet...Schema_1.json', '$schema': 'https://json...020-12/schema', 'additionalProperties': False, 'description': 'Immutable re...is forbidden.', ...}, format_checker=None)
args = ({'items': [{'excerpt_hash': '', 'excerpt_text': 'example text', 'item_id': 'i1', 'relevance_rationale': 'relevant', ...}], 'retrieval_set_id': 'PENDING', 'retrieval_timestamp': '2026-01-01T00:00:00Z', 'schema_version': 1, ...},)
kwargs = {}, error = <ValidationError: "'' should be non-empty">

    def validate(self, *args, **kwargs):
        for error in self.iter_errors(*args, **kwargs):
>           raise error
E           jsonschema.exceptions.ValidationError: '' should be non-empty
E           
E           Failed validating 'minLength' in schema['properties']['items']['items']['properties']['excerpt_hash']:
E               {'type': 'string',
E                'minLength': 1,
E                'description': 'Hash of excerpt_text (or canonical bytes) to '
E                               'guarantee immutability.'}
E           
E           On instance['items'][0]['excerpt_hash']:
E               ''

.venv/lib/python3.13/site-packages/jsonschema/validators.py:450: ValidationError

The above exception was the direct cause of the following exception:

    def test_missing_excerpt_hash_hard_fails():
        schema = load_retrieval_set_schema_v1()
        rs = _base_retrieval()
    
        rs["items"][0]["excerpt_hash"] = ""
        with pytest.raises(F10_InternalInvariantBroken):
>           validate_retrieval_set(rs, schema=schema)

src/aletheia_forensis/advisory/tests/test_retrieval_set.py:120: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

retrieval_set = {'items': [{'excerpt_hash': '', 'excerpt_text': 'example text', 'item_id': 'i1', 'relevance_rationale': 'relevant', ...}], 'retrieval_set_id': 'PENDING', 'retrieval_timestamp': '2026-01-01T00:00:00Z', 'schema_version': 1, ...}

    def validate_retrieval_set(
        retrieval_set: Dict[str, Any],
        *,
        schema: Dict[str, Any],
        expected_retrieval_set_id: Optional[str] = None,
    ) -> None:
        """
        Dict-level validation for RetrievalSet artifacts.
    
        This function enforces:
        - Schema validation (Draft 2020-12)
        - Internal invariants (source_id references, unique source_ids)
        - excerpt_hash must be present, valid blake3 hex, and bind excerpt_text
        - Optional retrieval_set_id binding (caller supplies expected id)
        """
        # Schema validation
        try:
            Draft202012Validator(schema).validate(retrieval_set)
        except Exception as exc:
>           raise F1_SchemaViolation(str(exc)) from exc
E           aletheia_forensis.advisory.validate.F1_SchemaViolation: '' should be non-empty
E           
E           Failed validating 'minLength' in schema['properties']['items']['items']['properties']['excerpt_hash']:
E               {'type': 'string',
E                'minLength': 1,
E                'description': 'Hash of excerpt_text (or canonical bytes) to '
E                               'guarantee immutability.'}
E           
E           On instance['items'][0]['excerpt_hash']:
E               ''

src/aletheia_forensis/advisory/retrieval_validate.py:117: F1_SchemaViolation
__________________________________ test_expected_retrieval_set_id_binding_success __________________________________

    def test_expected_retrieval_set_id_binding_success():
        schema = load_retrieval_set_schema_v1()
        rs = _base_retrieval()
        real_id = compute_retrieval_set_id(rs)
        rs["retrieval_set_id"] = real_id
    
        # Should not raise
>       validate_retrieval_set(rs, schema=schema, expected_retrieval_set_id=real_id)

src/aletheia_forensis/advisory/tests/test_retrieval_set.py:154: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

retrieval_set = {'items': [{'excerpt_hash': 'b58b24c3baeb30cb7a65e91c7af4c4e04045eaf10812e3d3380d5cb322594d19', 'excerpt_text': 'examp...09a447859bc66772e75ab51659e893ad9e4ad11d9407', 'retrieval_timestamp': '2026-01-01T00:00:00Z', 'schema_version': 1, ...}

    def validate_retrieval_set(
        retrieval_set: Dict[str, Any],
        *,
        schema: Dict[str, Any],
        expected_retrieval_set_id: Optional[str] = None,
    ) -> None:
        """
        Dict-level validation for RetrievalSet artifacts.
    
        This function enforces:
        - Schema validation (Draft 2020-12)
        - Internal invariants (source_id references, unique source_ids)
        - excerpt_hash must be present, valid blake3 hex, and bind excerpt_text
        - Optional retrieval_set_id binding (caller supplies expected id)
        """
        # Schema validation
        try:
            Draft202012Validator(schema).validate(retrieval_set)
        except Exception as exc:
            raise F1_SchemaViolation(str(exc)) from exc
    
        # Minimal structural expectations (defense-in-depth beyond jsonschema)
        if "schema_version" not in retrieval_set or not isinstance(retrieval_set["schema_version"], str):
>           raise F10_InternalInvariantBroken("Missing or invalid schema_version")
E           aletheia_forensis.advisory.validate.F10_InternalInvariantBroken: Missing or invalid schema_version

src/aletheia_forensis/advisory/retrieval_validate.py:121: F10_InternalInvariantBroken
__________________ test_run_library_with_advisory_packet_is_deterministic_given_identical_inputs ___________________

    def test_run_library_with_advisory_packet_is_deterministic_given_identical_inputs():
        evaluated_claims = [
            _claim(cid="c1", outcome=ClaimOutcome.TRUE),
        ]
    
        out1 = run_library_with_advisory(
            evaluated_claims=evaluated_claims,
            all_claim_ids=["c1"],
            evidence_snapshot_id="e1",
            policy_snapshot_id="p1",
            stop_state="UNKNOWN",
            determinism_envelope=_advisory_determinism_dict(),
            advisory_enabled=True,
        )
    
        out2 = run_library_with_advisory(
            evaluated_claims=evaluated_claims,
            all_claim_ids=["c1"],
            evidence_snapshot_id="e1",
            policy_snapshot_id="p1",
            stop_state="UNKNOWN",
            determinism_envelope=_advisory_determinism_dict(),
            advisory_enabled=True,
        )
    
        assert out1.termination == out2.termination
        assert out1.advisory_packet is not None
        assert out2.advisory_packet is not None
    
        # Deterministic packet ID across identical inputs
        assert (
>           out1.advisory_packet.advisory_packet_id
            == out2.advisory_packet.advisory_packet_id
        )
E       AttributeError: 'dict' object has no attribute 'advisory_packet_id'

src/aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py:151: AttributeError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/advisory/tests/test_cli.py::test_cli_requires_retrieval_set_mapping_when_referenced - assert 2 == 0
FAILED src/aletheia_forensis/advisory/tests/test_cli.py::test_cli_retrieval_set_rejects_wrong_id_binding - AssertionError: assert 'mismatch' in 'invalid f10_internal_invariant_broken missing or invalid schema_version\n'
FAILED src/aletheia_forensis/advisory/tests/test_cli.py::test_cli_retrieval_set_rejects_internal_field_mismatch - AssertionError: assert 'retrieval_set_id field mismatch' in 'invalid f10_internal_invariant_broken missing or i...
FAILED src/aletheia_forensis/advisory/tests/test_language_guard.py::test_authoritative_language_is_forbidden[This is definitely the correct version.] - Failed: DID NOT RAISE <class 'aletheia_forensis.advisory.validate.F4_AuthorityLeakage'>
FAILED src/aletheia_forensis/advisory/tests/test_language_guard.py::test_authoritative_language_is_forbidden[This is the correct version.] - Failed: DID NOT RAISE <class 'aletheia_forensis.advisory.validate.F4_AuthorityLeakage'>
FAILED src/aletheia_forensis/advisory/tests/test_language_guard.py::test_authoritative_language_is_forbidden[This is confirmed to be correct.] - Failed: DID NOT RAISE <class 'aletheia_forensis.advisory.validate.F4_AuthorityLeakage'>
FAILED src/aletheia_forensis/advisory/tests/test_language_guard.py::test_authoritative_language_is_forbidden[This proves the file is mislabeled.] - Failed: DID NOT RAISE <class 'aletheia_forensis.advisory.validate.F4_AuthorityLeakage'>
FAILED src/aletheia_forensis/advisory/tests/test_language_guard.py::test_authoritative_language_is_forbidden[The authoritative result is X.] - Failed: DID NOT RAISE <class 'aletheia_forensis.advisory.validate.F4_AuthorityLeakage'>
FAILED src/aletheia_forensis/advisory/tests/test_language_guard.py::test_authoritative_language_is_forbidden[Final decision: keep this one.] - Failed: DID NOT RAISE <class 'aletheia_forensis.advisory.validate.F4_AuthorityLeakage'>
FAILED src/aletheia_forensis/advisory/tests/test_language_guard.py::test_authoritative_language_is_forbidden[This file is a duplicate of the other.] - Failed: DID NOT RAISE <class 'aletheia_forensis.advisory.validate.F4_AuthorityLeakage'>
FAILED src/aletheia_forensis/advisory/tests/test_retrieval_set.py::test_missing_excerpt_text_hard_fails - aletheia_forensis.advisory.validate.F1_SchemaViolation: '' should be non-empty
FAILED src/aletheia_forensis/advisory/tests/test_retrieval_set.py::test_missing_excerpt_hash_hard_fails - aletheia_forensis.advisory.validate.F1_SchemaViolation: '' should be non-empty
FAILED src/aletheia_forensis/advisory/tests/test_retrieval_set.py::test_expected_retrieval_set_id_binding_success - aletheia_forensis.advisory.validate.F10_InternalInvariantBroken: Missing or invalid schema_version
FAILED src/aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py::test_run_library_with_advisory_packet_is_deterministic_given_identical_inputs - AttributeError: 'dict' object has no attribute 'advisory_packet_id'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `0467276b-9bcc-4da2-953f-49faa269d385`

(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
.....................................                                                                        [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `9d17f939-2dc0-4358-b728-b6d6e1803a98`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
......................................                                                                       [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `1f227da4-3bab-43a0-9fca-38d3e97dd5a1`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
..........................................  

---

## Source user message `63b46871-280d-43d5-99ed-8ed1d4114f60`

(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
.............................................                                                                [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `fbb7321c-44bb-4391-8da2-64506fc70678`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
..............................................                                                               [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `feff9f5e-ad7d-4046-9ab9-9169fb8013c7`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
..................................................                                                           [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `cbbfe9d4-3b54-4677-923f-e05d764aa1a7`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests/test_schema_immutability.py -q
F                                                                                                            [100%]
===================================================== FAILURES =====================================================
_____________________________________ test_schema_resource_bytes_are_immutable _____________________________________

    def test_schema_resource_bytes_are_immutable():
        # Ensure loader still works (dialect/$id/check_schema enforcement stays in place)
        a = load_advisory_packet_schema_v1()
        r = load_retrieval_set_schema_v1()
        assert isinstance(a, dict)
        assert isinstance(r, dict)
    
        for filename, pinned in _PINNED.items():
            raw = _read_schema_bytes(filename)
    
            # Must be valid UTF-8 (schemas are text resources)
            raw.decode("utf-8")
    
            actual = _b3_hex(raw)
>           assert pinned != "PIN_ME", (
                f"Schema pin not set for {filename}. "
                f"Set _PINNED[{filename!r}] = {actual!r}"
            )
E           AssertionError: Schema pin not set for AdvisoryPacketSchema_1.json. Set _PINNED['AdvisoryPacketSchema_1.json'] = '3f7bcda84400e429b6cd4afb77c9d430fbddfd0d94f8976aac0cf642dc305737'
E           assert 'PIN_ME' != 'PIN_ME'

src/aletheia_forensis/advisory/tests/test_schema_immutability.py:54: AssertionError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/advisory/tests/test_schema_immutability.py::test_schema_resource_bytes_are_immutable - AssertionError: Schema pin not set for AdvisoryPacketSchema_1.json. Set _PINNED['AdvisoryPacketSchema_1.json'] ...
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `ec5bf59f-5981-48da-a766-bee394f10cf2`

(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests/test_schema_immutability.py -q
F                                                                                                            [100%]
===================================================== FAILURES =====================================================
_____________________________________ test_schema_resource_bytes_are_immutable _____________________________________

    def test_schema_resource_bytes_are_immutable():
        # Ensure loader still works (dialect/$id/check_schema enforcement stays in place)
        a = load_advisory_packet_schema_v1()
        r = load_retrieval_set_schema_v1()
        assert isinstance(a, dict)
        assert isinstance(r, dict)
    
        for filename, pinned in _PINNED.items():
            raw = _read_schema_bytes(filename)
    
            # Must be valid UTF-8 (schemas are text resources)
            raw.decode("utf-8")
    
            actual = _b3_hex(raw)
>           assert pinned != "PIN_ME", (
                f"Schema pin not set for {filename}. "
                f"Set _PINNED[{filename!r}] = {actual!r}"
            )
E           AssertionError: Schema pin not set for RetrievalSetSchema_1.json. Set _PINNED['RetrievalSetSchema_1.json'] = 'bcfca96d97208ac70243ed1723c4579a9f3721c95129a8bb5e883412da48ff6a'
E           assert 'PIN_ME' != 'PIN_ME'

src/aletheia_forensis/advisory/tests/test_schema_immutability.py:54: AssertionError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/advisory/tests/test_schema_immutability.py::test_schema_resource_bytes_are_immutable - AssertionError: Schema pin not set for RetrievalSetSchema_1.json. Set _PINNED['RetrievalSetSchema_1.json'] = 'b...
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `084a609e-613c-47cc-aa04-b8c3e0d7fcc4`

(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests/test_schema_immutability.py -q
.                                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `0e105472-9573-4481-83b9-ed34b5c8de4a`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests/test_schema_loader_isolation.py -q
..                                                                                                           [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `2e264153-794c-4fb3-8912-dbd05bfc7582`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
PYTHONPATH=src .venv/bin/pytest -q
...........................F........................                                                         [100%]
===================================================== FAILURES =====================================================
_________________________________ test_advisory_packet_is_not_authoritative_input __________________________________

    def test_advisory_packet_is_not_authoritative_input():
        """
        No code outside src/aletheia_forensis/advisory may import advisory.
    
        This includes other subsystems' tests under src/aletheia_forensis/*/tests:
        those tests should validate authoritative behavior without consuming advisory.
        """
        src_root = _repo_src_root()
        advisory_root = src_root / "advisory"
    
        violations: list[str] = []
    
        for path in _iter_python_files(src_root):
            # Advisory package may import itself freely.
            if advisory_root in path.parents or path == advisory_root:
                continue
    
            text = path.read_text(encoding="utf-8", errors="strict")
            for i, line in enumerate(text.splitlines(), start=1):
                # Only match on import statements (avoid comments/strings as much as possible)
                if not line.lstrip().startswith(("from ", "import ")):
                    continue
                if any(r.search(line) for r in _RE_FORBIDDEN):
                    rel = path.relative_to(src_root)
                    violations.append(f"{rel}:{i}: {line.strip()}")
    
>       assert not violations, (
            "Advisory must remain non-authoritative and out-of-band. "
            "Found forbidden imports of aletheia_forensis.advisory outside the advisory package:\n"
            + "\n".join(violations)
        )
E       AssertionError: Advisory must remain non-authoritative and out-of-band. Found forbidden imports of aletheia_forensis.advisory outside the advisory package:
E         aletheia_forensis/advisory/validate.py:22: from aletheia_forensis.advisory.retrieval_binding import (
E         aletheia_forensis/advisory/hypotheses.py:14: from aletheia_forensis.advisory.build import (
E         aletheia_forensis/advisory/runner.py:4: from aletheia_forensis.advisory.config import AdvisoryConfig
E         aletheia_forensis/advisory/runner.py:5: from aletheia_forensis.advisory.build import build_advisory_packet
E         aletheia_forensis/advisory/runner.py:6: from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
E         aletheia_forensis/advisory/runner.py:7: from aletheia_forensis.advisory.explain import (
E         aletheia_forensis/advisory/retrieval_validate.py:16: from aletheia_forensis.advisory.validate import (
E         aletheia_forensis/advisory/retrieval_validate.py:21: from aletheia_forensis.advisory.retrieval_ids import compute_retrieval_set_id
E         aletheia_forensis/advisory/presentation.py:15: from aletheia_forensis.advisory.object import AdvisoryPacket
E         aletheia_forensis/advisory/cli.py:22: from aletheia_forensis.advisory.load import (
E         aletheia_forensis/advisory/cli.py:26: from aletheia_forensis.advisory.object import AdvisoryPacket
E         aletheia_forensis/advisory/cli.py:27: from aletheia_forensis.advisory.presentation import render_advisory_packet
E         aletheia_forensis/advisory/cli.py:28: from aletheia_forensis.advisory.validate import (
E         aletheia_forensis/advisory/cli.py:33: from aletheia_forensis.advisory.retrieval_validate import (
E         aletheia_forensis/advisory/language_guard.py:17: from aletheia_forensis.advisory.validate import F4_AuthorityLeakage
E         aletheia_forensis/advisory/build.py:21: from aletheia_forensis.advisory.ids import compute_advisory_packet_id
E         aletheia_forensis/advisory/build.py:22: from aletheia_forensis.advisory.language_guard import enforce_language_safety
E         aletheia_forensis/advisory/build.py:23: from aletheia_forensis.advisory.validate import (
E         aletheia_forensis/advisory/explain.py:14: from aletheia_forensis.advisory.build import (
E         aletheia_forensis/advisory/post_run.py:24: from aletheia_forensis.advisory.config import AdvisoryConfig
E         aletheia_forensis/advisory/post_run.py:25: from aletheia_forensis.advisory.runner import maybe_run_advisory
E         aletheia_forensis/advisory/tests/test_schema_load.py:5: from aletheia_forensis.advisory.load import (
E         aletheia_forensis/advisory/tests/test_schema_immutability.py:17: from aletheia_forensis.advisory.load import (
E         aletheia_forensis/advisory/tests/test_cli_contract.py:24: from aletheia_forensis.advisory.cli import main
E         aletheia_forensis/advisory/tests/test_cli_contract.py:25: from aletheia_forensis.advisory.build import (
E         aletheia_forensis/advisory/tests/test_cli_contract.py:30: from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
E         aletheia_forensis/advisory/tests/test_advisory_validation.py:3: from aletheia_forensis.advisory.build import (
E         aletheia_forensis/advisory/tests/test_advisory_validation.py:8: from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
E         aletheia_forensis/advisory/tests/test_advisory_validation.py:9: from aletheia_forensis.advisory.validate import (
E         aletheia_forensis/advisory/tests/test_advisory_validation.py:14: from aletheia_forensis.advisory.retrieval_binding import (
E         aletheia_forensis/advisory/tests/test_advisory_validation.py:114: from aletheia_forensis.advisory.validate import validate_advisory_packet
E         aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py:13: from aletheia_forensis.advisory.post_run import run_library_with_advisory
E         aletheia_forensis/advisory/tests/test_language_guard.py:3: from aletheia_forensis.advisory.build import (
E         aletheia_forensis/advisory/tests/test_language_guard.py:8: from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
E         aletheia_forensis/advisory/tests/test_language_guard.py:9: from aletheia_forensis.advisory.validate import F4_AuthorityLeakage
E         aletheia_forensis/advisory/tests/test_schema_loader_isolation.py:12: from aletheia_forensis.advisory.load import (
E         aletheia_forensis/advisory/tests/test_retrieval_set.py:4: from aletheia_forensis.advisory.retrieval_ids import compute_retrieval_set_id
E         aletheia_forensis/advisory/tests/test_retrieval_set.py:5: from aletheia_forensis.advisory.retrieval_validate import (
E         aletheia_forensis/advisory/tests/test_retrieval_set.py:8: from aletheia_forensis.advisory.load import load_retrieval_set_schema_v1
E         aletheia_forensis/advisory/tests/test_retrieval_set.py:9: from aletheia_forensis.advisory.validate import (
E         aletheia_forensis/advisory/tests/test_inertness.py:5: from aletheia_forensis.advisory.runner import maybe_run_advisory
E         aletheia_forensis/advisory/tests/test_inertness.py:6: from aletheia_forensis.advisory.config import AdvisoryConfig
E         aletheia_forensis/advisory/tests/test_cli.py:9: from aletheia_forensis.advisory.cli import main
E         aletheia_forensis/advisory/tests/test_cli.py:10: from aletheia_forensis.advisory.build import (
E         aletheia_forensis/advisory/tests/test_cli.py:15: from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
E         aletheia_forensis/advisory/tests/test_cli.py:16: from aletheia_forensis.advisory.retrieval_binding import (
E         aletheia_forensis/advisory/tests/test_cli.py:19: from aletheia_forensis.advisory.retrieval_ids import compute_retrieval_set_id
E         aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py:3: from aletheia_forensis.advisory.build import (
E         aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py:8: from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
E         aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py:9: from aletheia_forensis.advisory.retrieval_binding import (
E         aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py:12: from aletheia_forensis.advisory.validate import F3_DeterminismEnvelopeError
E       assert not ['aletheia_forensis/advisory/validate.py:22: from aletheia_forensis.advisory.retrieval_binding import (', 'aletheia_fo...ory_packet_schema_v1', 'aletheia_forensis/advisory/runner.py:7: from aletheia_forensis.advisory.explain import (', ...]

src/aletheia_forensis/advisory/tests/test_non_consumption.py:77: AssertionError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/advisory/tests/test_non_consumption.py::test_advisory_packet_is_not_authoritative_input - AssertionError: Advisory must remain non-authoritative and out-of-band. Found forbidden imports of aletheia_for...
............................................................................................................ [ 94%]
......                                                                                                       [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `34a94794-f993-41d9-8686-778791eba277`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests/test_non_consumption.py -q
PYTHONPATH=src .venv/bin/pytest -q
.                                                                                                            [100%]
............................................................................................................ [ 94%]
......                                                                                                       [100%]
(deck@steamdeck aletheia-forensis)$ 

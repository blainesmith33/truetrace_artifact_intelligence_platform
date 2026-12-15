# Historical standalone artifact — src/aletheia_forensis/tests/test_identity_ids.py

Conversation: 2b (697e2fcc-9d90-8332-9c6c-a217cd677a5b)
Raw JSON message ID: fe3d770d-7635-4a7a-b69b-7c177bf40200
Payload ordinal: 74
Original path: src/aletheia_forensis/tests/test_identity_ids.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed here.

import copy
import re
import pytest

from aletheia_forensis.identity.ids import (
    derive_cut_descriptor_id,
    derive_identity_object_id,
    UnsupportedSchemaVersionError,
    InvalidObjectError,
    CUT_DESCRIPTOR_SCHEMA_V1,
    IDENTITY_OBJECT_SCHEMA_V1,
)


_BLAKE3_RE = re.compile(r"^blake3:[0-9a-f]{64}$")


def test_cut_descriptor_id_is_deterministic_and_format_valid():
    cd = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Theatrical",
        "cut_notes": "Original release cut",
    }

    a = derive_cut_descriptor_id(cd)
    b = derive_cut_descriptor_id(cd)

    assert a == b
    assert _BLAKE3_RE.match(a)


def test_cut_descriptor_id_key_order_does_not_matter():
    cd1 = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Director's Cut",
        "cut_notes": "Longer",
    }
    cd2 = {
        "cut_notes": "Longer",
        "cut_name": "Director's Cut",
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
    }

    assert derive_cut_descriptor_id(cd1) == derive_cut_descriptor_id(cd2)


def test_cut_descriptor_id_changes_when_material_changes():
    cd = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Theatrical",
        "cut_notes": "Original",
    }
    cd2 = copy.deepcopy(cd)
    cd2["cut_notes"] = "Original release"

    assert derive_cut_descriptor_id(cd) != derive_cut_descriptor_id(cd2)


def test_identity_object_id_is_deterministic_and_format_valid():
    ident = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "title": "Alien",
        "release_year": 1979,
        "cut": {
            "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
            "cut_name": "Theatrical",
            "cut_notes": "",
        },
    }

    a = derive_identity_object_id(ident)
    b = derive_identity_object_id(ident)

    assert a == b
    assert _BLAKE3_RE.match(a)


def test_identity_object_id_key_order_does_not_matter_deep():
    ident1 = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "title": "Alien",
        "release_year": 1979,
        "cut": {
            "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
            "cut_name": "Theatrical",
            "cut_notes": "",
        },
    }
    ident2 = {
        "cut": {
            "cut_notes": "",
            "cut_name": "Theatrical",
            "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        },
        "release_year": 1979,
        "title": "Alien",
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
    }

    assert derive_identity_object_id(ident1) == derive_identity_object_id(ident2)


def test_identity_object_id_changes_when_any_material_field_changes():
    ident = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "title": "Alien",
        "release_year": 1979,
        "cut": {
            "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
            "cut_name": "Theatrical",
            "cut_notes": "",
        },
    }
    ident2 = copy.deepcopy(ident)
    ident2["release_year"] = 1980

    assert derive_identity_object_id(ident) != derive_identity_object_id(ident2)


def test_hard_fail_on_unsupported_schema_versions():
    cd = {"schema_version": "CutDescriptorSchema:999", "cut_name": "X", "cut_notes": ""}
    with pytest.raises(UnsupportedSchemaVersionError):
        derive_cut_descriptor_id(cd)

    ident = {"schema_version": "IdentityObjectSchema:999", "title": "X", "release_year": 2000}
    with pytest.raises(UnsupportedSchemaVersionError):
        derive_identity_object_id(ident)


def test_hard_fail_on_non_mapping_inputs():
    with pytest.raises(InvalidObjectError):
        derive_cut_descriptor_id(["not", "a", "mapping"])

    with pytest.raises(InvalidObjectError):
        derive_identity_object_id("not a mapping")

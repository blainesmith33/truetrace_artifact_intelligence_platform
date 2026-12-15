from aletheia_forensis.dupe_mislabel.ids import blake3_id_from_obj


def test_blake3_id_from_obj_is_deterministic_for_equivalent_objects():
    a = {"b": 2, "a": 1, "c": {"y": 9, "x": 8}}
    b = {"c": {"x": 8, "y": 9}, "a": 1, "b": 2}

    ida = blake3_id_from_obj(a)
    idb = blake3_id_from_obj(b)

    assert ida == idb
    assert ida.startswith("blake3:")
    assert len(ida) == len("blake3:") + 64

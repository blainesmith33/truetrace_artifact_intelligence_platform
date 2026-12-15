from aletheia_forensis.dupe_mislabel.canonical import canonical_json_bytes


def test_canonical_json_bytes_is_deterministic_for_dict_key_order():
    a = {"b": 2, "a": 1, "c": {"y": 9, "x": 8}}
    b = {"c": {"x": 8, "y": 9}, "a": 1, "b": 2}

    ba = canonical_json_bytes(a)
    bb = canonical_json_bytes(b)

    assert ba == bb
    assert ba == b'{"a":1,"b":2,"c":{"x":8,"y":9}}'


def test_canonical_json_bytes_preserves_list_order():
    a = {"x": [1, 2, 3]}
    b = {"x": [3, 2, 1]}
    assert canonical_json_bytes(a) != canonical_json_bytes(b)


def test_canonical_json_bytes_rejects_nan():
    try:
        canonical_json_bytes({"x": float("nan")})
        raise AssertionError("expected canonicalization to reject NaN")
    except ValueError:
        pass

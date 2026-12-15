# tests/test_dev_diagnosis_bucket_rounding.py

from __future__ import annotations

from aletheia_forensis.dev_diagnosis_test import _bucket_seconds


def test_bucket_seconds_round_half_up_boundary_cases() -> None:
    # bucket=10, verify "half up" behavior at x.5 boundaries.
    # These cases would differ under Python's ties-to-even round().
    assert _bucket_seconds(5.0, 10) == 10    # 0.5 -> 1
    assert _bucket_seconds(25.0, 10) == 30   # 2.5 -> 3
    assert _bucket_seconds(45.0, 10) == 50   # 4.5 -> 5


def test_bucket_seconds_basic_cases() -> None:
    assert _bucket_seconds(0.0, 10) == 0
    assert _bucket_seconds(1.0, 10) == 0
    assert _bucket_seconds(9.9, 10) == 10
    assert _bucket_seconds(10.0, 10) == 10
    assert _bucket_seconds(14.9, 10) == 10
    assert _bucket_seconds(15.0, 10) == 20

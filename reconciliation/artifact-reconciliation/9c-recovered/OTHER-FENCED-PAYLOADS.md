# Remaining historical matched blocks

## Block 0, line 1516

```python
sec = _ffprobe_duration_seconds(p)
if sec is None:
    ffprobe_available = False
else:
    duration_seconds_to_evidence_object_ids.setdefault(sec, []).append(ev_obj.evidence_object_id)
```

## Block 1, line 1530

```python
if not ffprobe_available:
    pass
else:
    # emit POSSIBLE_SAME_RUNTIME
```

## Block 2, line 1592

```
.
```

## Block 4, line 2251

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"
```

## Block 6, line 2789

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"
```

## Block 9, line 3589

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/operator/tests/test_operator_doctor_report_persist.py -q
```

## Block 10, line 3640

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/operator/tests/test_operator_doctor_report_persist.py -q
```

## Block 13, line 4560

```
doctor_findings_verified: DUPLICATE_CONTENT,POSSIBLE_SAME_RUNTIME
```

## Block 14, line 4591

```python
persist_evidence_object_immutable(
    evidence_store_root=...,
    obj=...
)
```

## Block 15, line 4600

```python
persist_evidence_object_immutable(root_evidence_dir, ev)
```

## Block 16, line 4606

```
TypeError: persist_evidence_object_immutable() takes 0 positional arguments but 2 were given
```

## Block 18, line 4959

```
doctor_findings_verified: DUPLICATE_CONTENT,POSSIBLE_SAME_RUNTIME
```

## Block 19, line 4987

```python
path = persist_doctor_report(root_evidence_dir, report)
```

## Block 20, line 4993

```python
path = persist_doctor_report(evidence_store_root=root_evidence_dir, report=report)
```

## Block 22, line 5336

```
doctor_findings_verified: DUPLICATE_CONTENT,POSSIBLE_SAME_RUNTIME
```

## Block 24, line 5813

```py
assert len(codes) == 2
assert codes == ["DUPLICATE_CONTENT", "POSSIBLE_SAME_RUNTIME"]
```

## Block 26, line 6269

```
doctor_findings_verified: NO_ISSUES_DETECTED
```


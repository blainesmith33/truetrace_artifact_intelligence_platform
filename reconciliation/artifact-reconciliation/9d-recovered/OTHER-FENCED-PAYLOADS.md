# Remaining historical matched blocks

## Block 0, line 1434

```json
["DUPLICATE", "QUALITY_DIVERGENCE"]
```

## Block 1, line 1450

```python
"allowed_issue_types": ["DUPLICATE", "QUALITY_DIVERGENCE"]
```

## Block 3, line 2214

```bash
find "/run/media/deck/20 TB/TV Shows/Taken" -type f \
  \( -iname "*.mkv" -o -iname "*.mp4" -o -iname "*.avi" -o -iname "*.mov" -o -iname "*.m4v" \) \
  -print0 | xargs -0 -n 1 ffprobe -v error -show_entries format=duration -of default=nk=1:nw=1 \
  | awk '{print $1}' | sort -nr | head -n 1
```

## Block 4, line 2313

```bash
find "/run/media/deck/20 TB/TV Shows/V" -type f \
  \( -iname "*.mkv" -o -iname "*.mp4" -o -iname "*.avi" -o -iname "*.mov" -o -iname "*.m4v" \) \
  -print0 | xargs -0 -n 1 ffprobe -v error -show_entries format=duration -of default=nk=1:nw=1 \
  | awk '{print $1}' | sort -nr | head -n 1
```

## Block 5, line 2385

```bash
find "/run/media/deck/20 TB/TV Shows/V" -type f \
  \( -iname "*.mkv" -o -iname "*.mp4" -o -iname "*.avi" -o -iname "*.mov" -o -iname "*.m4v" \) \
  -print0 | xargs -0 -n 1 -I{} sh -c 'd=$(ffprobe -v error -show_entries format=duration -of default=nk=1:nw=1 "{}" 2>/dev/null | head -n 1); if [ -n "$d" ]; then printf "%012.3f %s\n" "$d" "{}"; fi' \
  | sort -nr | head -n 10
```

## Block 7, line 3541

```bash
PYTHONPATH=src .venv/bin/pytest -q
```

## Block 8, line 3546

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/path/to/your/test/folder"
```

## Block 9, line 3568

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/TV Shows/Taken"
```

## Block 10, line 3574

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/TV Shows/V"
```

## Block 12, line 4373

```bash
PYTHONPATH=src .venv/bin/pytest -q
```

## Block 13, line 4379

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
```

## Block 14, line 5111

```bash
ffprobe -v error -print_format json -show_format -show_streams -show_chapters "/run/media/deck/20 TB/diagnosis_test/BONES_S1_D1_B_Title1(main).mkv" > /tmp/bones_ffprobe.json
wc -c /tmp/bones_ffprobe.json
head -n 40 /tmp/bones_ffprobe.json
```

## Block 16, line 5854

```bash
PYTHONPATH=src .venv/bin/pytest -q
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
```

## Block 19, line 7518

```bash
PYTHONPATH=src .venv/bin/pytest -q
```

## Block 20, line 7523

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
```

## Block 21, line 7676

```
/run/media/deck/20 TB/diagnosis_test/
```

## Block 22, line 7681

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
```


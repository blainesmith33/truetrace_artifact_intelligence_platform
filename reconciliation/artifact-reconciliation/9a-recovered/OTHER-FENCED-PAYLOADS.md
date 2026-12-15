# Remaining historical fenced blocks (not current instructions)

## Block 7, line 746

```
tests/test_doctor_report_schema.py
tests/test_doctor_report_binding.py
tests/test_doctor_report_determinism.py
tests/test_operator_inertness.py
```

## Block 9, line 926

```
tests/test_operator_plan_emission.py
tests/test_operator_no_execution.py
tests/test_operator_run_binding.py
```

## Block 12, line 1146

```
tests/test_operator_runner_determinism.py
tests/test_operator_runner_scope.py
tests/test_operator_runner_no_side_effects.py
```

## Block 13, line 1658

```
src/aletheia_forensis/operator/schemas/OperatorScopeSchema_1.json
```

## Block 15, line 1715

```
src/aletheia_forensis/operator/object.py
```

## Block 17, line 1747

```
src/aletheia_forensis/operator/validate.py
```

## Block 19, line 1820

```
src/aletheia_forensis/operator/tests/test_operator_scope_validation.py
```

## Block 21, line 1960

```python
import aletheia_forensis.operator
from aletheia_forensis.operator import runner
```

## Block 22, line 2004

```text
operator/
├── schemas/
│   ├── DoctorReportSchema_1.json
│   └── OperatorScopeSchema_1.json
```

## Block 23, line 2126

```text
pkg_a/foo/
pkg_b/foo/
```

## Block 24, line 3292

```py
schema_version = obj.get("schema_version")
if not isinstance(schema_version, str): raise SchemaError(...)
```

## Block 37, line 4281

```bash
PYTHONPATH=src pytest -q
```

## Block 38, line 4296

```bash
PYTHONPATH=src pytest src/aletheia_forensis/operator/tests -q
```

## Block 39, line 4351

```bash
python3 -m pip install pytest
```

## Block 40, line 4357

```bash
PYTHONPATH=src pytest -q
```

## Block 41, line 4369

```bash
PYTHONPATH=src python3 -m pytest -q
```

## Block 42, line 4383

```bash
sudo python3 -m pip install pytest
```

## Block 43, line 4389

```bash
PYTHONPATH=src pytest -q
```

## Block 44, line 4399

```bash
PYTHONPATH=src python3 -m pytest -q
```

## Block 45, line 4442

```bash
python3 --version
```

## Block 46, line 4456

```bash
sudo pacman -S python-pip
```

## Block 47, line 4482

```bash
ls -la .venv
```

## Block 48, line 4487

```bash
source .venv/bin/activate
```

## Block 49, line 4494

```bash
PYTHONPATH=src pytest -q
```

## Block 50, line 4499

```bash
PYTHONPATH=src python -m pytest -q
```

## Block 51, line 4507

```bash
ls -la .venv/bin
```

## Block 52, line 4513

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q
```

## Block 53, line 4553

```bash
source .venv/bin/activate
```

## Block 54, line 4558

```bash
PYTHONPATH=src pytest -q
```

## Block 55, line 4563

```bash
PYTHONPATH=src python -m pytest -q
```

## Block 56, line 4678

```bash
source .venv/bin/activate
```

## Block 57, line 4684

```bash
PYTHONPATH=src python -m aletheia_forensis.run_library --help
```

## Block 58, line 4689

```bash
PYTHONPATH=src python run_library.py --help
```

## Block 59, line 4699

```bash
PYTHONPATH=src python -m aletheia_forensis.run_library --input-dir /path/to/movies_test
```

## Block 60, line 4704

```bash
PYTHONPATH=src python -m aletheia_forensis.run_library /path/to/movies_test
```

## Block 61, line 4709

```bash
PYTHONPATH=src python -m aletheia_forensis.run_library --config /path/to/config.json
```

## Block 62, line 4750

```bash
PYTHONPATH=src python run_library.py --help
```

## Block 63, line 4761

```bash
sed -n '1,200p' run_library.py
```

## Block 64, line 4767

```bash
sed -n '1,200p' src/aletheia_forensis/run_library.py
```

## Block 65, line 4782

```bash
rg -n "argparse|click|typer|fire|__main__|if __name__ == '__main__'" run_library.py src/aletheia_forensis/run_library.py src/aletheia_forensis/runners -S
```

## Block 66, line 4793

```bash
PYTHONPATH=src python -c "from aletheia_forensis.run_library import run_library; run_library(..., input_dir='...')"
```

## Block 67, line 4804

```bash
PYTHONPATH=src python run_library.py --help
```

## Block 68, line 4827

```
(deck@steamdeck aletheia-forensis)$ (deck@steamdeck aletheia-forensis)$ ...
```

## Block 69, line 4840

```bash
PYTHONPATH=src python run_library.py --help
```

## Block 70, line 4847

```bash
sed -n '1,200p' run_library.py
```

## Block 71, line 4852

```bash
sed -n '1,200p' src/aletheia_forensis/run_library.py
```

## Block 72, line 4876

```bash
sed -n '1,200p' src/aletheia_forensis/run_library.py
```

## Block 73, line 4902

```bash
sed -n '1,200p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/run_library.py
```

## Block 74, line 4996

```bash
PYTHONPATH=src rg -n "movies|library|scan|walk|root_dir|input_dir|media_dir|directory|pathlib\.Path\(|os\.walk\(|glob\(" src/aletheia_forensis -S
```

## Block 75, line 5008

```bash
sed -n '1,200p' src/aletheia_forensis/dev_smoke.py
```

## Block 76, line 5012

```bash
sed -n '1,200p' src/aletheia_forensis/dev_smoke_quality.py
```

## Block 77, line 5043

```bash
sed -n '1,200p' src/aletheia_forensis/dev_smoke.py
```

## Block 78, line 5177

```bash
reset
```

## Block 79, line 5184

```bash
sed -n '1,200p' src/aletheia_forensis/dev_smoke.py
```

## Block 80, line 5325

```bash
PYTHONPATH=src rg -n "os\.walk\(|Path\(|pathlib\.Path|rglob\(|glob\(|iterdir\(|walk\(|scan|library_root|input_dir|media_dir|movies_test" src/aletheia_forensis -S
```

## Block 81, line 5335

```bash
PYTHONPATH=src rg -n "def main\(|if __name__ == .__main__.|argparse|click|typer" src/aletheia_forensis -S
```

## Block 82, line 5347

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_smoke
```

## Block 83, line 5388

```bash
PYTHONPATH=src rg -n "os\.walk\(|Path\(|pathlib\.Path|rglob\(|glob\(|iterdir\(|walk\(|scan|library_root|input_dir|media_dir|movies_test" src/aletheia_forensis -S
```

## Block 84, line 5394

```bash
PYTHONPATH=src python -m aletheia_forensis.operator.live_movies_test /path/to/movies_test
```

## Block 86, line 5682

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_movies_test /path/to/movies_test
```

## Block 87, line 5690

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_movies_test ~/movies_test
```

## Block 88, line 5730

```bash
find /home/deck -maxdepth 4 -type d -name "movies_test" 2>/dev/null
```

## Block 89, line 5741

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_movies_test "/home/deck/WHATEVER/movies_test"
```

## Block 90, line 5752

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_movies_test "$HOME/movies_test"
```

## Block 91, line 5779

```
(1)(deck@steamdeck aletheia-forensis)$ (deck@steamdeck aletheia-forensis)$ ...
```

## Block 92, line 5795

```bash
find /home/deck -maxdepth 6 -type d -name "movies_test" 2>/dev/null
```

## Block 93, line 5801

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_movies_test "/home/deck/.../movies_test"
```

## Block 94, line 5831

```bash
find /home/deck -type d -name "movies_test" 2>/dev/null
```

## Block 95, line 5879

```bash
ls -la /run/media/deck 2>/dev/null
```

## Block 96, line 5885

```bash
find /run/media/deck -type d -iname "*movie*" 2>/dev/null | head
```

## Block 97, line 5893

```bash
ls -la /mnt 2>/dev/null
ls -la /media 2>/dev/null
```

## Block 98, line 5900

```bash
find /mnt /media -type d -iname "*movie*" 2>/dev/null | head
```

## Block 99, line 5911

```bash
find / -type f -name "SomeMovieFile.mkv" 2>/dev/null | head
```

## Block 100, line 5922

```bash
ls -la /run/media/deck 2>/dev/null
```

## Block 101, line 5928

```bash
ls -la /mnt /media 2>/dev/null
```

## Block 102, line 5946

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"
```

## Block 103, line 5953

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_movies_test /run/media/deck/20\ TB/movies_test
```

## Block 104, line 5995

```bash
source .venv/bin/activate
python - <<'PY'
from pathlib import Path
from blake3 import blake3

root = Path("/run/media/deck/20 TB/movies_test")
files = sorted([p for p in root.rglob("*") if p.is_file()])

print("FILES:", len(files))
for p in files:
    h = blake3()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    print(f"{p} | {p.stat().st_size} | {h.hexdigest()}")
PY
```

## Block 105, line 6024

```bash
ls -lah "/run/media/deck/20 TB/movies_test"
```

## Block 106, line 6030

```bash
find "/run/media/deck/20 TB/movies_test" -type f -maxdepth 3 -print
```

## Block 107, line 6107

```bash
source .venv/bin/activate
python - <<'PY'
from pathlib import Path
from blake3 import blake3

root = Path("/run/media/deck/20 TB/movies_test")
files = sorted([p for p in root.rglob("*") if p.is_file()])

print("FILES:", len(files))
for p in files:
    h = blake3()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    print(f"{p} | {p.stat().st_size} | {h.hexdigest()}")
PY
```

## Block 109, line 6434

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"
```

## Block 111, line 6730

```
.
```

## Block 113, line 6895

```bash
source .venv/bin/activate
PYTHONPATH=src pytest -q
```


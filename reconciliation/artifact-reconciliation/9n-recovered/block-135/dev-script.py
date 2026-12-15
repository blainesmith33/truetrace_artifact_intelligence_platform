from pathlib import Path
import re

root = Path("src/aletheia_forensis")
hits = []
for p in root.rglob("*.py"):
    s = p.read_text("utf-8", errors="ignore")
    if "DEV_DIAGNOSIS_TEST_OK" in s or "dev_diagnosis_test" in s:
        hits.append(p)
print("\n".join(str(x) for x in hits))

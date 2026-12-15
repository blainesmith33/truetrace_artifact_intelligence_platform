from __future__ import annotations
import re
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/tests/test_quality_persist.py")
s = p.read_text(encoding="utf-8")

orig = s

# f"{...quality_object_id...}.json"  -> f"{...quality_object_id.replace(':','_')...}.json"
s = re.sub(
    r'f"\{([^}]*\bquality_object_id\b[^}]*)\}\.json"',
    lambda m: f'f"{{{m.group(1)}.replace(\':\', \'_\')}}.json"',
    s,
)

# "<expr>.quality_object_id + '.json'" -> "<expr>.quality_object_id.replace(':','_') + '.json'"
s = re.sub(
    r'(\bquality_object_id\b)\s*\+\s*([\'"])\.json\2',
    r'\1.replace(\':\', \'_\') + ".json"',
    s,
)

# Any direct use in path pieces like f"{declared_id}.json" where declared_id is set to quality_object_id
# (If the test uses a different variable name, the rg output above will show it.)
# We only apply a very conservative change here:
s = s.replace('f"{declared_id}.json"', 'f"{declared_id.replace(\':\', \'_\')}.json"')

if s == orig:
    print("NO_CHANGES_MADE (patterns not found; inspect rg output and adjust)")
else:
    p.write_text(s, encoding="utf-8")
    print("UPDATED:", p)

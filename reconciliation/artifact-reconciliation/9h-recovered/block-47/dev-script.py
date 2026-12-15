from __future__ import annotations
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/tests/test_quality_persist.py")
s = p.read_text(encoding="utf-8")

# Replace common expectation patterns if present.
s2 = s.replace('f"{qo.quality_object_id}.json"', 'f"{qo.quality_object_id.replace(\':\', \'_\')}.json"')
s2 = s2.replace('f"{quality_object.quality_object_id}.json"', 'f"{quality_object.quality_object_id.replace(\':\', \'_\')}.json"')
s2 = s2.replace('f"{quality_object_id}.json"', 'f"{quality_object_id.replace(\':\', \'_\')}.json"')

if s2 == s:
    print("NO_CHANGES_MADE (test file did not match expected patterns)")
else:
    p.write_text(s2, encoding="utf-8")
    print("UPDATED:", p)

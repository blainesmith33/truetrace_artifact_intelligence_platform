from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Mapping


def write_json_atomic(path: Path, obj: Mapping[str, Any], *, indent: int = 2) -> None:
    """
    Atomically write JSON to `path` (same-directory temp file + os.replace).

    Determinism note:
      - This does not canonicalize; callers should provide already-final objects.
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    tmp = path.with_name(path.name + ".tmp")
    data = json.dumps(obj, indent=indent, sort_keys=True) + "\n"

    with tmp.open("w", encoding="utf-8") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())

    os.replace(tmp, path)

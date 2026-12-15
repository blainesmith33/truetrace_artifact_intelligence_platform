from __future__ import annotations

from typing import Dict
import platform


def platform_fingerprint() -> Dict[str, str]:
    """
    Locked manifest requirement: platform_fingerprint (OS / kernel / arch).

    Keep this minimal and stable. Do not include timestamps, hostnames,
    environment variables, or anything that changes run-to-run on the same machine.
    """
    return {
        "os": platform.system(),
        "kernel": platform.release(),
        "arch": platform.machine(),
    }

"""
Subsystem 8 — Advisory Intelligence Layer
Execution configuration.

This switch MUST be honored by all runners.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class AdvisoryConfig:
    enabled: bool = False

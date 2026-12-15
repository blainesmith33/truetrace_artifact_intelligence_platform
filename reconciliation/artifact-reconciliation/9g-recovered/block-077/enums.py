from enum import Enum


class PQLevel(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    UNKNOWN = "UNKNOWN"


class ECLevel(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    UNKNOWN = "UNKNOWN"


class ComparisonOutcome(str, Enum):
    WINNER = "WINNER"
    LOSER = "LOSER"
    INDISTINGUISHABLE = "INDISTINGUISHABLE"
    UNKNOWN = "UNKNOWN"


class SafetyDisposition(str, Enum):
    SAFE_FOR_ACTION = "SAFE_FOR_ACTION"
    REQUIRES_ESCALATION = "REQUIRES_ESCALATION"

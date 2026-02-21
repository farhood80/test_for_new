from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Severity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class Decision(str, Enum):
    IGNORE = "ignore"
    REVIEW = "review"
    CONTAIN = "contain"


class ResponseAction(str, Enum):
    CREATE_TICKET = "create_ticket"
    NOTIFY_ANALYST = "notify_analyst"
    ISOLATE_HOST = "isolate_host"
    REVOKE_SESSION = "revoke_session"
    BLOCK_INDICATOR = "block_indicator"


@dataclass(frozen=True)
class SecurityEvent:
    source: str
    event_type: str
    asset_id: str
    severity: Severity
    confidence: float
    indicators: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)

    def normalized_confidence(self) -> float:
        return max(0.0, min(1.0, self.confidence))


@dataclass(frozen=True)
class SecuritySignal:
    event: SecurityEvent
    risk_score: float
    rationale: str

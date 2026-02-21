from __future__ import annotations

from .models import Decision, SecuritySignal


def decide(signal: SecuritySignal) -> Decision:
    """Apply simple policy thresholds to a signal."""
    risk = signal.risk_score

    if risk >= 0.75:
        return Decision.CONTAIN
    if risk >= 0.4:
        return Decision.REVIEW
    return Decision.IGNORE

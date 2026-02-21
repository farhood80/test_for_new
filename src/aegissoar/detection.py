from __future__ import annotations

from .models import SecurityEvent, SecuritySignal, Severity


_SEVERITY_WEIGHT = {
    Severity.LOW: 0.2,
    Severity.MEDIUM: 0.45,
    Severity.HIGH: 0.7,
    Severity.CRITICAL: 0.9,
}


def generate_signal(event: SecurityEvent) -> SecuritySignal:
    """Generate a normalized risk signal from a raw event."""
    base = _SEVERITY_WEIGHT[event.severity]
    confidence = event.normalized_confidence()

    indicator_bonus = min(0.2, 0.03 * len(event.indicators))
    privileged_bonus = 0.1 if "privileged" in event.tags else 0.0
    crown_jewel_bonus = 0.1 if "crown_jewel" in event.tags else 0.0

    risk = min(1.0, base * 0.6 + confidence * 0.4 + indicator_bonus + privileged_bonus + crown_jewel_bonus)
    rationale = (
        f"severity={event.severity.value}, confidence={confidence:.2f}, "
        f"indicators={len(event.indicators)}, tags={','.join(event.tags) or 'none'}"
    )

    return SecuritySignal(event=event, risk_score=risk, rationale=rationale)

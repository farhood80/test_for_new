from aegissoar.engine import process_event
from aegissoar.models import Decision, ResponseAction, SecurityEvent, Severity


def test_low_risk_event_is_ignored() -> None:
    event = SecurityEvent(
        source="siem",
        event_type="failed_login",
        asset_id="host-1",
        severity=Severity.LOW,
        confidence=0.2,
        indicators=[],
        tags=[],
    )

    result = process_event(event)

    assert result.decision == Decision.IGNORE
    assert result.actions == []


def test_medium_risk_event_requires_review() -> None:
    event = SecurityEvent(
        source="edr",
        event_type="suspicious_process",
        asset_id="host-2",
        severity=Severity.MEDIUM,
        confidence=0.7,
        indicators=["sha256:deadbeef"],
        tags=[],
    )

    result = process_event(event)

    assert result.decision == Decision.REVIEW
    assert ResponseAction.CREATE_TICKET in result.actions
    assert ResponseAction.NOTIFY_ANALYST in result.actions
    assert ResponseAction.BLOCK_INDICATOR in result.actions


def test_high_risk_privileged_event_triggers_containment() -> None:
    event = SecurityEvent(
        source="iam",
        event_type="impossible_travel",
        asset_id="finance-vault",
        severity=Severity.HIGH,
        confidence=0.9,
        indicators=["ip:10.10.10.10", "domain:evil.example"],
        tags=["privileged", "crown_jewel"],
    )

    result = process_event(event)

    assert result.signal.risk_score >= 0.75
    assert result.decision == Decision.CONTAIN
    assert result.actions[:2] == [ResponseAction.ISOLATE_HOST, ResponseAction.REVOKE_SESSION]


def test_confidence_is_clamped_into_valid_range() -> None:
    event = SecurityEvent(
        source="siem",
        event_type="test",
        asset_id="host-3",
        severity=Severity.CRITICAL,
        confidence=5.0,
    )

    result = process_event(event)
    assert result.signal.risk_score <= 1.0

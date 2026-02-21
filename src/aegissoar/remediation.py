from __future__ import annotations

from .models import Decision, ResponseAction, SecuritySignal


def build_response_plan(signal: SecuritySignal, decision: Decision) -> list[ResponseAction]:
    """Map a decision into executable response actions."""
    if decision == Decision.IGNORE:
        return []

    if decision == Decision.REVIEW:
        actions = [ResponseAction.CREATE_TICKET, ResponseAction.NOTIFY_ANALYST]
        if signal.event.indicators:
            actions.append(ResponseAction.BLOCK_INDICATOR)
        return actions

    # CONTAIN
    actions = [
        ResponseAction.ISOLATE_HOST,
        ResponseAction.REVOKE_SESSION,
        ResponseAction.CREATE_TICKET,
        ResponseAction.NOTIFY_ANALYST,
    ]
    if signal.event.indicators:
        actions.append(ResponseAction.BLOCK_INDICATOR)
    return actions

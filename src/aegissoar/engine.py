from __future__ import annotations

from dataclasses import dataclass

from .decisioning import decide
from .detection import generate_signal
from .models import Decision, ResponseAction, SecurityEvent, SecuritySignal
from .remediation import build_response_plan


@dataclass(frozen=True)
class ProcessingResult:
    signal: SecuritySignal
    decision: Decision
    actions: list[ResponseAction]


def process_event(event: SecurityEvent) -> ProcessingResult:
    """Run detection -> decisioning -> response planning."""
    signal = generate_signal(event)
    decision = decide(signal)
    actions = build_response_plan(signal, decision)
    return ProcessingResult(signal=signal, decision=decision, actions=actions)

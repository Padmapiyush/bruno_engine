from dataclasses import dataclass


@dataclass
class PrioritySignals:
    urgency: float
    deadline_proximity: float
    sender_importance: float
    business_impact: float
    overdue_status: float
    unresolved_dependencies: float


def compute_priority_score(s: PrioritySignals) -> tuple[float, str]:
    score = (
        s.urgency * 0.25
        + s.deadline_proximity * 0.20
        + s.sender_importance * 0.15
        + s.business_impact * 0.20
        + s.overdue_status * 0.10
        + s.unresolved_dependencies * 0.10
    )
    if score >= 85:
        label = "critical"
    elif score >= 70:
        label = "high"
    elif score >= 45:
        label = "medium"
    else:
        label = "low"
    return score, label

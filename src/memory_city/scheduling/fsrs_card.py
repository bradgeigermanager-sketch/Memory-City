from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from memory_city.core.validation import require_aware_datetime, require_finite_number


@dataclass(frozen=True)
class FSRSCard:
    card_id: UUID
    engram_id: UUID
    scheduler_name: str
    scheduler_version: str
    difficulty: float | None = None
    stability: float | None = None
    due_at: datetime | None = None
    last_reviewed_at: datetime | None = None

    def __post_init__(self):
        if not self.scheduler_name.strip() or not self.scheduler_version.strip():
            raise ValueError("Scheduler name and version are required")
        for name in ("difficulty", "stability"):
            value = getattr(self, name)
            require_finite_number(value, name)
            if value is not None and value < 0:
                raise ValueError(f"{name} cannot be negative")
        if self.due_at is not None:
            require_aware_datetime(self.due_at, "due_at")
        if self.last_reviewed_at is not None:
            require_aware_datetime(self.last_reviewed_at, "last_reviewed_at")

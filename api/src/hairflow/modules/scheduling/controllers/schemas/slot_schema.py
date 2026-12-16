from datetime import date
from dataclasses import dataclass, field, asdict
from typing import List


@dataclass
class SlotRequest:
    schedule_date: date = field(init=True)
    hairdresser_id: int = field(init=True)
    product_ids: List[int] = field(init=True)
    schedule_id: int | None = None

    def dict(self):
        return {k: str(v) for k, v in asdict(self).items()}


@dataclass
class ListItemSlotsResponse:
    total_duration_time: int
    slots: list[str]

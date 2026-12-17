from datetime import date, datetime, time
from dataclasses import dataclass, field, asdict
from typing import List


@dataclass
class ScheduleInWeekRequest:
    schedule_date: date = field(init=True)
    user_id: int = field(init=True)

    def dict(self):
        return {k: str(v) for k, v in asdict(self).items()}


@dataclass
class ScheduleInWeekResponse:
    id: int = None
    schedule_date: date = None
    status: str = None
    start_schedule_at: datetime = None
    end_schedule_at: datetime = None


@dataclass
class ScheduleRequest:
    hairdresser_id: int = field(init=True)
    user_id: int = field(init=True)
    schedule_date: date = field(init=True)
    start_time: time = field(init=True)
    duration_time: int = field(init=True)

    def dict(self):
        return {k: str(v) for k, v in asdict(self).items()}


@dataclass
class ScheduleUpdateRequest:
    schedule_date: date = field(init=True)
    start_time: time = field(init=True)
    duration_time: int = field(init=True)
    schedule_id: int = field(init=True)

    def dict(self):
        return {k: str(v) for k, v in asdict(self).items()}


@dataclass
class ScheduleResponse:
    id: int = None
    hairdresser_id: int = None
    user_id: int = None
    schedule_date: date = None
    status: str = None
    start_schedule_at: datetime = None
    end_schedule_at: datetime = None

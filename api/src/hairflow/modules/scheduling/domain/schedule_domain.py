from datetime import date, datetime
from dataclasses import dataclass
from enum import Enum


@dataclass
class ScheduleStatussesDomain(str, Enum):
    pending = 'pending'
    waiting_approve = 'waiting_approve'
    in_progress = 'in_progress'
    done = 'done'
    cancelled = 'cancelled'


@dataclass
class ScheduleDomain:
    id: int = None
    hairdresser_id: int = None
    user_id: int = None
    schedule_date: date = None
    status: ScheduleStatussesDomain = None
    expire_at: datetime = None
    start_schedule_at: datetime = None
    end_schedule_at: datetime = None

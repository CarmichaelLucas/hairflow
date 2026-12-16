from dataclasses import dataclass
from datetime import time
from enum import Enum


@dataclass
class HairdresserStatussesDomain(str, Enum):
    active = 'active'
    inactive = 'inactive'


@dataclass
class HairdresserDomain:
    id: int = None
    name: str = None
    status: HairdresserStatussesDomain = None
    start_time_work_at: time = None
    end_time_work_at: time = None
    start_time_rest_at: time = None
    end_time_rest_at: time = None

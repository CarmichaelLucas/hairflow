from dataclasses import dataclass
from decimal import Decimal
from enum import Enum


@dataclass
class OrderStatussesDomain(str, Enum):
    pending = 'pending'
    in_progress = 'in_progress'
    done = 'done'
    cancelled = 'cancelled'


@dataclass
class OrderDomain:
    id: int = None
    schedule_id: int = None
    total_price: Decimal = None
    status: OrderStatussesDomain = None

from dataclasses import dataclass, field, asdict
from typing import List
from decimal import Decimal
from datetime import date

@dataclass
class OrderRequest:
    schedule_id: int = field(init=True)
    product_ids: List[int] = field(init=True)

    def dict(self):
        return {k: str(v) for k, v in asdict(self).items()}


@dataclass
class OrderProductResponse:
    order_id: int
    order_total_price: Decimal
    hairdresser_name: str
    user_name: str
    user_email: str
    user_phone: str
    schedule_date: date
    schedule_id: int


@dataclass
class ProductOrderResponse:
    id: int
    price: Decimal
    description: str
    process_time: int


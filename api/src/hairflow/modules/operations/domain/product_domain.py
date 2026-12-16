from dataclasses import dataclass
from decimal import Decimal


@dataclass
class ProductDomain:
    id: int = None
    description: str = None
    price: Decimal = None
    process_time: int = None

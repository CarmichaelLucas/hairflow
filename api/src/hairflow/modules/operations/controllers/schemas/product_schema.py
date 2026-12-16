from dataclasses import dataclass


@dataclass
class ProductResponse:
    id: int
    description: str

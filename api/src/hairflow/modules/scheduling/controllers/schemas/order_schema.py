from dataclasses import dataclass, field, asdict
from typing import List


@dataclass
class OrderRequest:
    schedule_id: int = field(init=True)
    product_ids: List[int] = field(init=True)

    def dict(self):
        return {k: str(v) for k, v in asdict(self).items()}

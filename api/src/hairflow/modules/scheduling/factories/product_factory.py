from typing import List, Optional

from hairflow.core.models import Product
from hairflow.modules.scheduling.domain.product_domain import ProductDomain


class ProductFactory:
    def model_to_entity(self, model: Product) -> ProductDomain:
        return ProductDomain(
            id=model.id,
            description=model.description,
            price=model.price,
            process_time=model.process_time
        )

    def model_to_entity_list(self, model_list: List[Product]) -> Optional[List[ProductDomain]]:
        return [self.model_to_entity(model=model) for model in model_list]

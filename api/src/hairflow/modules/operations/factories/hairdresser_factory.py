from typing import List, Optional

from hairflow.core.models import Hairdresser
from hairflow.modules.operations.domain.hairdresser_domain import HairdresserDomain


class HairdresserFactory:
    def model_to_entity_list(self, model_list: List[Hairdresser]) -> Optional[List[HairdresserDomain]]:
        return [self.model_to_entity(model=model) for model in model_list]

    def model_to_entity(self, model: Hairdresser) -> HairdresserDomain:
        return HairdresserDomain(
            id=model.id,
            name=model.name
        )

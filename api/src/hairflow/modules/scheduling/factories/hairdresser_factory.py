from hairflow.core.models import Hairdresser
from hairflow.modules.scheduling.domain.hairdresser_domain import HairdresserDomain


class HairdresserFactory:
    def model_to_entity(self, model: Hairdresser) -> HairdresserDomain:
        return HairdresserDomain(
            id=model.id,
            name=model.name,
            status=model.status,
            start_time_work_at=model.start_time_work_at,
            end_time_work_at=model.end_time_work_at,
            start_time_rest_at=model.start_time_rest_at,
            end_time_rest_at=model.end_time_rest_at
        )

from typing import List, Optional

from hairflow.core.models import Schedule
from hairflow.modules.scheduling.domain.schedule_domain import ScheduleDomain


class ScheduleFactory:
    def model_to_entity(self, model: Schedule) -> ScheduleDomain:
        return ScheduleDomain(
            id=model.id,
            hairdresser_id=model.hairdresser_id,
            user_id=model.user_id,
            schedule_date=model.schedule_date,
            status=model.status,
            expire_at=model.expire_at,
            start_schedule_at=model.start_schedule_at,
            end_schedule_at=model.end_schedule_at
        )

    def model_to_entity_list(self, model_list: List[Schedule]) -> Optional[List[ScheduleDomain]]:
        return [self.model_to_entity(model=model) for model in model_list]

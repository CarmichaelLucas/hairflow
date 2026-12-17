from datetime import timedelta, datetime

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow import logger
from hairflow.modules.scheduling.domain.schedule_domain import ScheduleDomain, ScheduleStatussesDomain
from hairflow.modules.scheduling.repositories.schedule_repository import ScheduleRepository


class UpdaterReservationScheduleAtService:
    def __init__(self, session: AsyncSession) -> None:
        self.schedule_repository = ScheduleRepository(session=session)

    async def __call__(self, params: dict) -> ScheduleDomain:
        try:
            return await self.__execute(params=params)
        except Exception as e:
            logger.error(f'Schedule::UpdaterReservationScheduleDateServiceError: {str(e)}')
            raise

    async def __execute(self, params: dict) -> ScheduleDomain:
        start_date = datetime.combine(params.schedule_date, params.start_time)
        end_date = start_date + timedelta(seconds=params.duration_time)

        entity = ScheduleDomain(
            id=params.schedule_id,
            status=ScheduleStatussesDomain.waiting_approve.value,
            start_schedule_at=start_date,
            end_schedule_at=end_date
        )

        return await self.schedule_repository.update_reservation(entity=entity)

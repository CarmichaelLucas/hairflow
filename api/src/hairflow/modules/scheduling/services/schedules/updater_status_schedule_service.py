from sqlalchemy.ext.asyncio import AsyncSession

from hairflow import logger
from hairflow.modules.scheduling.domain.schedule_domain import ScheduleDomain
from hairflow.modules.scheduling.repositories.schedule_repository import ScheduleRepository


class UpdaterStatusScheduleService:
    def __init__(self, session: AsyncSession) -> None:
        self.schedule_repository = ScheduleRepository(session=session)

    async def __call__(self, schedule_id: int, schedule_status: str) -> ScheduleDomain:
        try:
            return await self.__execute(schedule_id=schedule_id, schedule_status=schedule_status)
        except Exception as e:
            logger.error(f'Schedule::UpdaterStatusScheduleServiceError: {str(e)}')
            raise

    async def __execute(self, schedule_id: int, schedule_status: str) -> ScheduleDomain:
        return await self.schedule_repository.update_status_schedule(
            id=schedule_id,
            status=schedule_status
        )

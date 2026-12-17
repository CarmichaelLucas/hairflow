from datetime import date
from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow import logger
from hairflow.modules.scheduling.domain.schedule_domain import ScheduleDomain
from hairflow.modules.scheduling.repositories.schedule_repository import ScheduleRepository


class GetAllScheduleByFilstersService:
    def __init__(self, session: AsyncSession) -> None:
        self.schedule_repository = ScheduleRepository(session=session)

    async def __call__(self, schedule_date: date, status: str | None = None) -> int:
        try:
            return await self.__get_schedules_by_filters(
                schedule_date=schedule_date,
                status=status
            )
        except Exception as e:
            logger.error(f'Schedule::GetAllScheduleByFilstersServiceError: {str(e)}')
            raise

    async def __get_schedules_by_filters(
        self,
        schedule_date: date,
        status: str | None = None
    ) -> Optional[List[ScheduleDomain]]:
        return await self.schedule_repository.get_by_filters(schedule_date=schedule_date, status=status)

from datetime import date, timedelta
from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow import logger
from hairflow.modules.scheduling.domain.schedule_domain import ScheduleDomain
from hairflow.modules.scheduling.repositories.schedule_repository import ScheduleRepository

WORK_DAYS_IN_WEEK = 5


class ListerInWeekService:
    def __init__(self, session: AsyncSession) -> None:
        self.schedule_repository = ScheduleRepository(session=session)

    async def __call__(self, schedule_date: date, user_id: int) -> int:
        try:
            # Workdays are from Monday to Saturday, with Sunday being a day of rest ^^.
            start_date = schedule_date - timedelta(days=schedule_date.weekday())
            end_date = start_date + timedelta(days=WORK_DAYS_IN_WEEK)

            return await self.__get_schedules_in_week(
                user_id=user_id,
                start_date=start_date,
                end_date=end_date
            )
        except Exception as e:
            logger.error(f'Schedule::ListerInWeekServiceError: {str(e)}')
            raise

    async def __get_schedules_in_week(
        self,
        user_id: int,
        start_date: date,
        end_date: date
    ) -> Optional[List[ScheduleDomain]]:
        return await self.schedule_repository.get_schedules_in_week(
            user_id=user_id,
            start_date=start_date,
            end_date=end_date,
        )

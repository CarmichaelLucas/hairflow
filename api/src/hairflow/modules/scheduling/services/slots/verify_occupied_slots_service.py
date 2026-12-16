from typing import List
from datetime import datetime, date, time

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow import logger
from hairflow.modules.scheduling.repositories.schedule_repository import ScheduleRepository


class VerifyOccupiedSlotsService:
    def __init__(self, session: AsyncSession) -> None:
        self.schedule_repository = ScheduleRepository(session=session)

    async def __call__(
        self,
        hairdresser_id: int,
        schedule_date: date,
        start_time_rest_at: time,
        end_time_rest_at: time,
        schedule_id: int = None
    ) -> List[tuple]:
        try:
            return await self.__execute(
                hairdresser_id=hairdresser_id,
                schedule_date=schedule_date,
                start_time_rest_at=start_time_rest_at,
                end_time_rest_at=end_time_rest_at,
                schedule_id=schedule_id
            )
        except Exception as e:
            logger.error(f'Slots::VerifyOccupiedSlotsServiceError: {str(e)}')
            raise

    async def __execute(
        self,
        hairdresser_id: int,
        schedule_date: date,
        start_time_rest_at: time,
        end_time_rest_at: time,
        schedule_id: int = None
    ) -> List[tuple]:

        rest_of_work_by_hairdresser = (
            datetime.combine(schedule_date, start_time_rest_at),
            datetime.combine(schedule_date, end_time_rest_at)
        )

        intervals = await self.schedule_repository.get_by_active_schedules(
            schedule_date=schedule_date,
            hairdresser_id=hairdresser_id,
            schedule_id=schedule_id
        )

        intervals.append(rest_of_work_by_hairdresser)

        return intervals

from datetime import timedelta, datetime

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow import logger
from hairflow.modules.scheduling.domain.schedule_domain import ScheduleDomain, ScheduleStatussesDomain
from hairflow.modules.scheduling.repositories.schedule_repository import ScheduleRepository


class CreatorReservationService:
    def __init__(self, session: AsyncSession) -> None:
        self.schedule_repository = ScheduleRepository(session=session)

    async def __call__(self, params: dict) -> ScheduleDomain:
        try:
            return await self.__execute(params=params)
        except Exception as e:
            logger.error(f'Schedule::CreatorReservationServiceError: {str(e)}')
            raise

    async def __execute(self, params: dict) -> ScheduleDomain:
        start_date = datetime.combine(params.get('schedule_date'), params.get('start_time'))
        end_date = start_date + timedelta(seconds=params.get('duration_time'))

        exists = await self.schedule_repository.exists_reservation_schedule(
            hairdresser_id=params.get('hairdresser_id'),
            start_date=start_date,
            end_date=end_date
        )

        if exists:
            raise Exception(f'Foi encontrado um agendamento em andamento para o mesmo Slot')

        entity = ScheduleDomain(
            hairdresser_id=params.get('hairdresser_id'),
            user_id=params.get('user_id'),
            schedule_date=params.get('schedule_date'),
            status=ScheduleStatussesDomain.pending.value,
            expire_at=(datetime.now() + timedelta(minutes=5)),
            start_schedule_at=start_date,
            end_schedule_at=end_date
        )

        return await self.schedule_repository.create_reservation(entity=entity)

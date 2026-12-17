from datetime import datetime, date
from hairflow import logger
from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_, update

from hairflow.modules.scheduling.domain.schedule_domain import ScheduleDomain, ScheduleStatussesDomain
from hairflow.modules.scheduling.factories.schedule_factory import ScheduleFactory
from hairflow.core.models import Schedule


class ScheduleRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.factory = ScheduleFactory()

    async def get_by_active_schedules(
        self,
        schedule_date: date,
        hairdresser_id: int,
        schedule_id: int = None
    ) -> Optional[List[tuple]]:
        try:
            stmt = (
                select(
                    Schedule.start_schedule_at,
                    Schedule.end_schedule_at
                )
                .where(
                    Schedule.hairdresser_id == hairdresser_id,
                    Schedule.schedule_date == schedule_date,
                    or_(
                        and_(
                            Schedule.status == ScheduleStatussesDomain.pending.value,
                            Schedule.expire_at > datetime.now(),
                        ),
                        Schedule.status == ScheduleStatussesDomain.waiting_approve.value,
                    ),
                )
            )

            if schedule_id is not None:
                stmt = stmt.where(Schedule.id != schedule_id)

            result = await self.session.execute(stmt)
            intervals = result.all()

            if not intervals:
                return []

            return [(start_time, end_time) for start_time, end_time in intervals]
        except Exception as e:
            logger.error(f'Erro ao localizar intervalos de vagas já preenchida no dia {schedule_date}: {str(e)}')
            raise

    async def get_schedules_in_week(
        self,
        start_date: date,
        end_date: date,
        user_id: int
    ) -> Optional[List[ScheduleDomain]]:
        try:
            stmt = (
                select(
                    Schedule.id,
                    Schedule.hairdresser_id,
                    Schedule.user_id,
                    Schedule.schedule_date,
                    Schedule.status,
                    Schedule.expire_at,
                    Schedule.start_schedule_at,
                    Schedule.end_schedule_at
                ).where(
                    Schedule.user_id == user_id,
                    Schedule.schedule_date.between(start_date, end_date),
                    or_(
                        Schedule.status == ScheduleStatussesDomain.waiting_approve.value,
                        Schedule.status == ScheduleStatussesDomain.in_progress.value
                    )
                ).order_by(Schedule.schedule_date)
            )

            result = await self.session.execute(stmt)
            model_list = result.all()

            if not model_list:
                return []

            return self.factory.model_to_entity_list(model_list=model_list)
        except Exception as e:
            logger.error(f'Erro ao buscar agendamentos da semana: {str(e)}')
            raise

    async def create_reservation(self, entity: ScheduleDomain) -> ScheduleDomain:
        try:
            model = Schedule(
                hairdresser_id=entity.hairdresser_id,
                user_id=entity.user_id,
                schedule_date=entity.schedule_date,
                status=entity.status,
                expire_at=entity.expire_at,
                start_schedule_at=entity.start_schedule_at,
                end_schedule_at=entity.end_schedule_at
            )

            self.session.add(model)
            await self.session.flush()
            await self.session.refresh(model)

            return self.factory.model_to_entity(model=model)
        except Exception as e:
            logger.error(f'Erro para criar reserva: {str(e)}')
            raise

    async def update_reservation(
        self,
        entity: ScheduleDomain
    ) -> ScheduleDomain:
        try:
            stmt = (
                update(Schedule)
                .where(Schedule.id == entity.id)
                .values(
                    status = ScheduleStatussesDomain.waiting_approve.value,
                    expire_at = None,
                    start_schedule_at = entity.start_schedule_at,
                    end_schedule_at = entity.end_schedule_at
                )
            )

            await self.session.execute(stmt)
            await self.session.flush()

            model = await self.get_by_id(id=entity.id)
            return self.factory.model_to_entity(model=model)
        except Exception as e:
            logger.error(f'Erro para criar reserva: {str(e)}')
            raise

    async def update_status_schedule(self, id: int, status: str) -> ScheduleDomain:
        try:
            stmt = (
                update(Schedule)
                .where(Schedule.id == id)
                .values(
                    status = status,
                    expire_at = None
                )
            )

            await self.session.execute(stmt)
            await self.session.flush()

            model = await self.get_by_id(id=id)
            return self.factory.model_to_entity(model=model)
        except Exception as e:
            logger.error(f'Erro para atualizar agendamento: {str(e)}')
            raise

    async def get_by_id(self, id: int) -> ScheduleDomain:
        try:
            stmt = (
                select(
                    Schedule.id,
                    Schedule.hairdresser_id,
                    Schedule.user_id,
                    Schedule.schedule_date,
                    Schedule.status,
                    Schedule.expire_at,
                    Schedule.start_schedule_at,
                    Schedule.end_schedule_at
                )
                .where(Schedule.id == id)
            )

            result = await self.session.execute(stmt)
            model = result.first() or None

            if not model:
                return None
            
            return self.factory.model_to_entity(model=model)
        except Exception as e:
            logger.error(f'Erro para buscar o agendamento: {str(e)}')
            raise

    async def exists_reservation_schedule(
        self,
        hairdresser_id: int,
        start_date: datetime,
        end_date: datetime
    ) -> bool:
        try:
            stmt = (
                select(
                    select(Schedule)
                    .where(
                        Schedule.hairdresser_id == hairdresser_id,
                        Schedule.start_schedule_at < end_date,
                        Schedule.end_schedule_at > start_date,
                        or_(
                            and_(Schedule.status == ScheduleStatussesDomain.pending.value,
                                Schedule.expire_at > datetime.now()),
                            Schedule.status.in_([
                                ScheduleStatussesDomain.waiting_approve.value,
                                ScheduleStatussesDomain.in_progress.value,
                            ]),
                        ),
                    ).exists()
                )
            )

            result = await self.session.execute(stmt)
            schedule_exists = result.scalar()
            return bool(schedule_exists and schedule_exists[0])
        except Exception as e:
            logger.error(f'Erro ao encontrar um agendamento com o mesmo Slot: {str(e)}')
            raise

    async def get_by_filters(self, schedule_date: date, status: str | None = None) -> Optional[List[ScheduleDomain]]:
        try:
            stmt = (
                select(
                    Schedule.id,
                    Schedule.hairdresser_id,
                    Schedule.user_id,
                    Schedule.schedule_date,
                    Schedule.status,
                    Schedule.expire_at,
                    Schedule.start_schedule_at,
                    Schedule.end_schedule_at
                )
                .where(Schedule.schedule_date == schedule_date)
            )

            if status is not None:
                stmt = stmt.where(Schedule.status == status)

            result = await self.session.execute(stmt)
            model_list = result.all()

            if not model_list:
                return []
            
            return self.factory.model_to_entity_list(model_list=model_list)
        except Exception as e:
            logger.error(f'Erro para buscar os agendamentos: {str(e)}')
            raise

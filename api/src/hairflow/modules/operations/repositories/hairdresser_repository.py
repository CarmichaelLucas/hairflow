from typing import List, Optional
from hairflow import logger

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from hairflow.modules.operations.domain.hairdresser_domain import HairdresserDomain
from hairflow.modules.operations.factories.hairdresser_factory import HairdresserFactory
from hairflow.core.models import Hairdresser, HairdresserStatusses


class HairdresserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.factory = HairdresserFactory()

    async def save(self, entity: HairdresserDomain) -> HairdresserDomain:
        try:
            model = Hairdresser(
                name=entity.name,
                status=entity.status,
                start_time_work_at=entity.start_time_work_at,
                end_time_work_at=entity.end_time_work_at,
                start_time_rest_at=entity.start_time_rest_at,
                end_time_rest_at=entity.end_time_rest_at
            )

            self.session.add(model)
            await self.session.commit()
            await self.session.refresh(model)

            return self.factory.model_to_entity(model=model)
        except Exception as e:
            logger.error(f'Erro ao criar cabelereira: {str(e)}')
            raise

    async def get_by_all(self, status: str = HairdresserStatusses.active) -> Optional[List[HairdresserDomain]]:
        try:
            stmt = (
                select(
                    Hairdresser.id,
                    Hairdresser.name
                )
                .where(
                    Hairdresser.status == status
                )
            )
            result = await self.session.execute(stmt)
            model_list = result.all()

            if not model_list:
                return []

            return self.factory.model_to_entity_list(model_list=model_list)
        except Exception as e:
            logger.error(f'Erro ao localizar cabelereiras: {str(e)}')
            raise

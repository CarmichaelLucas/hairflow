from hairflow import logger

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from hairflow.modules.scheduling.domain.hairdresser_domain import HairdresserDomain
from hairflow.modules.scheduling.factories.hairdresser_factory import HairdresserFactory
from hairflow.core.models import Hairdresser


class HairdresserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.factory = HairdresserFactory()

    async def get_by_id(self, id: int) -> HairdresserDomain:
        try:
            stmt = (
                select(
                    Hairdresser.id,
                    Hairdresser.name,
                    Hairdresser.status,
                    Hairdresser.start_time_work_at,
                    Hairdresser.end_time_work_at,
                    Hairdresser.start_time_rest_at,
                    Hairdresser.end_time_rest_at,
                )
                .where(
                    Hairdresser.id == id
                )
            )
            result = await self.session.execute(stmt)
            model = result.first() or None

            if not model:
                return None

            return self.factory.model_to_entity(model=model)
        except Exception as e:
            logger.error(f'Erro ao localizar cabelereira pelo ID {id}: {str(e)}')
            raise

from datetime import time
from hairflow import logger

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow.modules.operations.domain.hairdresser_domain import HairdresserDomain, HairdresserStatussesDomain
from hairflow.modules.operations.repositories.hairdresser_repository import HairdresserRepository


class CreatorService:
    def __init__(self, session: AsyncSession) -> None:
        self.hairdresser_repository = HairdresserRepository(session=session)

    async def __call__(self, params: dict) -> HairdresserDomain:
        try:
            return await self.__save_user(params=params)
        except Exception as e:
            logger.error(f'Hairdresser::CreatorServiceError: {str(e)}')

    async def __save_user(self, params: dict) -> HairdresserDomain:
        
        entity = HairdresserDomain(
            name=params.get('name'),
            status=HairdresserStatussesDomain.active.value,
            start_time_work_at=self.__transform_time(params.get('start_time_work_at')),
            end_time_work_at=self.__transform_time(params.get('end_time_work_at')),
            start_time_rest_at=self.__transform_time(params.get('start_time_rest_at')),
            end_time_rest_at=self.__transform_time(params.get('end_time_rest_at')),
        )

        return await self.hairdresser_repository.save(entity=entity)

    def __transform_time(self, value: int) -> time:
        try:
            return time(value)
        except Exception as e:
            logger.error(f'Erro ao converter em horas o valor recebido: {str(e)}')
            raise

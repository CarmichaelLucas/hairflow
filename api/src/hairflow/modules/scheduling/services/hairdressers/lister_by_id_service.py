from sqlalchemy.ext.asyncio import AsyncSession

from hairflow import logger
from hairflow.modules.scheduling.domain.hairdresser_domain import HairdresserDomain
from hairflow.modules.scheduling.repositories.hairdresser_repository import HairdresserRepository


class ListerByIdService:
    def __init__(self, session: AsyncSession) -> None:
        self.hairdresser_repository = HairdresserRepository(session=session)

    async def __call__(self, hairdresser_id: int) -> HairdresserDomain:
        try:
            hairdresser = await self.__get_hairdresser_by_id(hairdresser_id=hairdresser_id)

            if not hairdresser:
                raise Exception(f'Nenhuma cabelereiro(a) foi encontrado com o ID: {hairdresser_id}')

            return hairdresser
        except Exception as e:
            logger.error(f'Hairdresser::ListerByIdServiceError: {str(e)}')
            raise

    async def __get_hairdresser_by_id(self, hairdresser_id: int) -> HairdresserDomain:
        return await self.hairdresser_repository.get_by_id(id=hairdresser_id)

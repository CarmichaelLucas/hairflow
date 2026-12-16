from typing import List, Optional
from hairflow import logger

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow.modules.operations.domain.hairdresser_domain import HairdresserDomain
from hairflow.modules.operations.repositories.hairdresser_repository import HairdresserRepository


class ListerAllService:
    def __init__(self, session: AsyncSession) -> None:
        self.hairdresser_repository = HairdresserRepository(session=session)

    async def __call__(self) -> Optional[List[HairdresserDomain]]:
        try:
            return await self.__get_hairdresser_all()
        except Exception as e:
            logger.error(f'Hairdresser::ListerAllServiceError: {str(e)}')

    async def __get_hairdresser_all(self) -> Optional[List[HairdresserDomain]]:
        return await self.hairdresser_repository.get_by_all()

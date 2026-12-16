from typing import List, Optional
from hairflow import logger

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow.modules.operations.domain.product_domain import ProductDomain
from hairflow.modules.operations.repositories.product_repository import ProductRepository


class ListerAllService:
    def __init__(self, session: AsyncSession) -> None:
        self.product_repository = ProductRepository(session=session)

    async def __call__(self) -> Optional[List[ProductDomain]]:
        try:
            return await self.__get_product_all()
        except Exception as e:
            logger.error(f'Product::ListerAllServiceError: {str(e)}')

    async def __get_product_all(self) -> Optional[List[ProductDomain]]:
        return await self.product_repository.get_by_all()

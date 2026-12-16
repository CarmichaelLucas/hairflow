from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow import logger
from hairflow.modules.scheduling.domain.product_domain import ProductDomain
from hairflow.modules.scheduling.repositories.product_repository import ProductRepository


class GetProcessTimeService:
    def __init__(self, session: AsyncSession) -> None:
        self.product_repository = ProductRepository(session=session)

    async def __call__(self, product_ids: List[int]) -> int:
        try:
            product_list = await self.__get_products_by_ids(product_ids=product_ids)

            if not product_list:
                raise Exception(f'Nenhum produto foi encontrado com os IDs: {product_ids}')

            return await self.__total_process_time(product_list=product_list)
        except Exception as e:
            logger.error(f'Product::GetProcessTimeServiceError: {str(e)}')
            raise

    async def __get_products_by_ids(self, product_ids: List[int]) -> Optional[List[ProductDomain]]:
        return await self.product_repository.get_by_ids(ids=product_ids)

    async def __total_process_time(self, product_list: List[int]) -> int:
        total_process_time = 0

        for p in product_list:
            total_process_time = total_process_time + p.process_time

        return total_process_time

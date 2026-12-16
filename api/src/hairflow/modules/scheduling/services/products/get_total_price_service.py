from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow import logger
from hairflow.modules.scheduling.domain.product_domain import ProductDomain
from hairflow.modules.scheduling.repositories.product_repository import ProductRepository


class GetTotalPriceService:
    def __init__(self, session: AsyncSession) -> None:
        self.product_repository = ProductRepository(session=session)

    async def __call__(self, product_ids: List[int]) -> int:
        try:
            products = await self.__get_products_by_ids(product_ids=product_ids)

            if not products:
                raise Exception(f'Nenhum produto foi encontrado com os IDs: {product_ids}')

            total_price = 0
            for p in products:
                total_price = total_price + p.price

            return total_price
        except Exception as e:
            logger.error(f'Product::GetTotalPriceServiceError: {str(e)}')
            raise

    async def __get_products_by_ids(self, product_ids: List[int]) -> Optional[List[ProductDomain]]:
        return await self.product_repository.get_by_ids(ids=product_ids)

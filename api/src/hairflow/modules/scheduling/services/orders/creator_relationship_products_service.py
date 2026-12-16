from typing import List

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow import logger
from hairflow.modules.scheduling.repositories.order_products_repository import OrderProductsRepository


class CreatorService:
    def __init__(self, session: AsyncSession) -> None:
        self.order_product_repository = OrderProductsRepository(session=session)

    async def __call__(self, order_id: int, product_ids: List[int]) -> None:
        try:
            await self.__execute(order_id=order_id, product_ids=product_ids)
        except Exception as e:
            logger.error(f'OrderProducts::CreatorServiceError: {str(e)}')
            raise

    async def __execute(self, order_id: int, product_ids: List[int]) -> None:
        await self.order_product_repository.save(order_id=order_id, product_ids=product_ids)

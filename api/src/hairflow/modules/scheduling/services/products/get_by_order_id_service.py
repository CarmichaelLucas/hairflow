from sqlalchemy.ext.asyncio import AsyncSession

from hairflow import logger

from hairflow.modules.scheduling.repositories.order_products_repository import OrderProductsRepository


class GetByOrderIdService:
    def __init__(self, session: AsyncSession) -> None:
        self.order_product_repository = OrderProductsRepository(session=session)

    async def __call__(self, order_id: int) -> dict:
        try:
            return await self.__get_products_by_order_id(order_id=order_id)
        except Exception as e:
            logger.error(f'Product::GetByOrderIdServiceError: {str(e)}')
            raise

    async def __get_products_by_order_id(self, order_id: int) -> dict:
        return await self.order_product_repository.get_products_by_order_id(order_id=order_id)

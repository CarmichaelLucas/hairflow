from sqlalchemy.ext.asyncio import AsyncSession

from hairflow import logger

from hairflow.modules.scheduling.repositories.order_products_repository import OrderProductsRepository


class GetOrderByScheduleIdService:
    def __init__(self, session: AsyncSession) -> None:
        self.order_product_repository = OrderProductsRepository(session=session)

    async def __call__(self, schedule_id: int) -> dict:
        try:
            return await self.__get_order_by_schedule_id(schedule_id=schedule_id)
        except Exception as e:
            logger.error(f'Order::GetOrderByScheduleIdServiceError: {str(e)}')
            raise

    async def __get_order_by_schedule_id(self, schedule_id: int) -> dict:
        return await self.order_product_repository.get_order_by_schedule_id(schedule_id=schedule_id)

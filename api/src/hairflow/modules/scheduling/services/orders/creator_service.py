from decimal import Decimal

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow import logger
from hairflow.modules.scheduling.domain.order_domain import OrderDomain, OrderStatussesDomain
from hairflow.modules.scheduling.repositories.order_repository import OrderRepository


class CreatorService:
    def __init__(self, session: AsyncSession) -> None:
        self.order_repository = OrderRepository(session=session)

    async def __call__(self, schedule_id: int, total_price: Decimal) -> OrderDomain:
        try:
            return await self.__execute(schedule_id=schedule_id, total_price=total_price)
        except Exception as e:
            logger.error(f'Order::CreatorServiceError: {str(e)}')
            raise

    async def __execute(self, schedule_id: int, total_price: Decimal) -> OrderDomain:
        entity = OrderDomain(
            schedule_id=schedule_id,
            status=OrderStatussesDomain.pending.value,
            total_price=total_price
        )

        return await self.order_repository.save(entity=entity)

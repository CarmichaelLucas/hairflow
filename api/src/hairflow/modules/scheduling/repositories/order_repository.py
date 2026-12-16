from typing import List, Optional
from hairflow import logger

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from hairflow.modules.scheduling.domain.order_domain import OrderDomain, OrderStatussesDomain
from hairflow.modules.scheduling.factories.order_factory import OrderFactory
from hairflow.core.models import Order


class OrderRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.factory = OrderFactory()

    async def get_by_id(self, id: int) -> OrderDomain:
        try:
            stmt = (
                select(
                    Order.id,
                    Order.description,
                    Order.total_price,
                    Order.process_time
                )
                .where(Order.id == id)
            )

            result = await self.session.execute(stmt)
            model = result.first() or None

            if not model:
                return None

            return self.factory.model_to_entity(model=model)
        except Exception as e:
            logger.error(f'Erro ao buscar a ordem pelo ID: {id}: {str(e)}')
            raise


    async def save(self, entity: OrderDomain) -> OrderDomain:
        try:
            model = Order(
                schedule_id=entity.schedule_id,
                status=entity.status,
                total_price=entity.total_price
            )

            self.session.add(model)
            await self.session.commit()
            await self.session.refresh(model)

            return self.factory.model_to_entity(model=model)
        except Exception as e:
            logger.error(f'Erro ao criar a ordem: {str(e)}')
            raise

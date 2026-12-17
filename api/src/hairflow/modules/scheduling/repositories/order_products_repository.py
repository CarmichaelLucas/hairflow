from typing import List, Optional
from hairflow import logger

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select


from hairflow.modules.scheduling.domain.product_domain import ProductDomain
from hairflow.modules.scheduling.factories.product_factory import ProductFactory
from hairflow.core.models import OrderProduct, Order, Schedule, Hairdresser, User, Product


class OrderProductsRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.factory = ProductFactory()

    async def get_order_by_schedule_id(self, schedule_id: int):
        try:
            stmt = (
                select(
                    Order.id.label('order_id'),
                    Order.total_price.label('order_total_price'),
                    Hairdresser.name.label('hairdresser_name'),
                    User.name.label('user_name'),
                    User.email.label('user_email'),
                    User.phone.label('user_phone'),
                    Schedule.schedule_date.label('schedule_date'),
                    Schedule.id.label('schedule_id')
                )
                .join(Order, Schedule.id == Order.schedule_id)
                .join(Hairdresser, Schedule.hairdresser_id == Hairdresser.id)
                .join(User, User.id == Schedule.user_id)
                .where(Schedule.id == schedule_id)
            )

            result = await self.session.execute(stmt)
            model = result.first() or None

            if not model:
                return None

            return model
        except Exception as e:
            logger.error(f'Erro ao buscar dados da ordem via ScheduleID: {schedule_id}: {str(e)}')
            raise

    async def get_products_by_order_id(self, order_id: int):
        try:
            stmt = (
                select(
                    Product.id,
                    Product.description,
                    Product.price,
                    Product.process_time
                )
                .join(OrderProduct, OrderProduct.product_id == Product.id)
                .where(OrderProduct.order_id == order_id)
            )

            result = await self.session.execute(stmt)
            model_list = result.all()

            if not model_list:
                return None

            return model_list
        except Exception as e:
            logger.error(f'Erro ao buscar produtos da ordem via OrderID: {order_id}: {str(e)}')
            raise

    async def save(self, order_id: int, product_ids: List[int]) -> None:
        try:
            model_list = []

            for product_id in product_ids:
                model_list.append(
                    OrderProduct(
                        order_id=order_id,
                        product_id=product_id
                    )
                )

            self.session.add_all(model_list)
            await self.session.flush()

        except Exception as e:
            logger.error(f'Erro ao vincular os produtos a ordem: {str(e)}')
            raise

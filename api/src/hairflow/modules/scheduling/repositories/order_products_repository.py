from typing import List, Optional
from hairflow import logger

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from hairflow.modules.scheduling.domain.product_domain import ProductDomain
from hairflow.modules.scheduling.factories.product_factory import ProductFactory
from hairflow.core.models import OrderProduct, Order, Product


class OrderProductsRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.factory = ProductFactory()

    async def get_by_order_id(self, order_id: int) -> Optional[List[ProductDomain]]:
        try:
            stmt = (
                select(
                    Product.id,
                    Product.description,
                    Product.price,
                    Product.process_time
                )
                .join(OrderProduct.order_id == Order.id)
                .join(OrderProduct.product_id == Product.id)
                .where(Order.id == order_id)
            )

            result = await self.session.execute(stmt)
            model_list = result.all()

            if not model_list:
                return []

            return self.factory.model_to_entity_list(model_list=model_list)
        except Exception as e:
            logger.error(f'Erro ao buscar os produtos da ordem de ID: {order_id}: {str(e)}')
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

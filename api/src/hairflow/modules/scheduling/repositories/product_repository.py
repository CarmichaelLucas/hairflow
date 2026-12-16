from typing import List, Optional
from hairflow import logger

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from hairflow.modules.scheduling.domain.product_domain import ProductDomain
from hairflow.modules.scheduling.factories.product_factory import ProductFactory
from hairflow.core.models import Product


class ProductRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.factory = ProductFactory()

    async def get_by_id(self, id: int) -> ProductDomain:
        try:
            stmt = (
                select(
                    Product.id,
                    Product.description,
                    Product.price,
                    Product.process_time
                )
                .where(Product.id == id)
            )

            result = await self.session.execute(stmt)
            model = result.first() or None

            if not model:
                return None

            return self.factory.model_to_entity(model=model)
        except Exception as e:
            logger.error(f'Erro ao localizar produto pelo ID {id}: {str(e)}')
            raise

    async def get_by_ids(self, ids: List[int]) -> Optional[List[ProductDomain]]:
        try:
            stmt = (
                select(
                    Product.id,
                    Product.description,
                    Product.price,
                    Product.process_time
                )
                .where(Product.id.in_(ids))
            )

            result = await self.session.execute(stmt)
            model_list = result.all()

            if not model_list:
                return []

            return self.factory.model_to_entity_list(model_list=model_list)
        except Exception as e:
            logger.error(f'Erro ao localizar produtos pelos IDs {ids}: {str(e)}')
            raise

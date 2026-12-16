from typing import List, Optional
from hairflow import logger

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from hairflow.modules.operations.domain.product_domain import ProductDomain
from hairflow.modules.operations.factories.product_factory import ProductFactory
from hairflow.core.models import Product


class ProductRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.factory = ProductFactory()

    async def save(self, entity: ProductDomain) -> ProductDomain:
        try:
            model = Product(
                description=entity.description,
                price=entity.price,
                process_time=entity.process_time
            )

            self.session.add(model)
            await self.session.commit()
            await self.session.refresh(model)

            return self.factory.model_to_entity(model=model)
        except Exception as e:
            logger.error(f'Erro ao criar produto: {str(e)}')
            raise

    async def get_by_all(self) -> Optional[List[ProductDomain]]:
        try:
            stmt = (
                select(
                    Product.id,
                    Product.description
                )
                .order_by(Product.description)
            )

            result = await self.session.execute(stmt)
            model_list = result.all()

            if not model_list:
                return []

            return self.factory.model_to_entity_list(model_list=model_list)
        except Exception as e:
            logger.error(f'Erro ao localizar produtos: {str(e)}')
            raise

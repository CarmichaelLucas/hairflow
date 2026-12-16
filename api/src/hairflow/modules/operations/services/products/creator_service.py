from hairflow import logger

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow.modules.operations.domain.product_domain import ProductDomain
from hairflow.modules.operations.repositories.product_repository import ProductRepository


class CreatorService:
    def __init__(self, session: AsyncSession) -> None:
        self.product_repository = ProductRepository(session=session)

    async def __call__(self, params: dict) -> ProductDomain:
        try:
            return await self.__save_user(params=params)
        except Exception as e:
            logger.error(f'Product::CreatorServiceError: {str(e)}')

    async def __save_user(self, params: dict) -> ProductDomain:
        entity = ProductDomain(
            description=params.get('description'),
            price=float(params.get('price')),
            process_time=int(params.get('process_time'))
        )

        return await self.product_repository.save(entity=entity)

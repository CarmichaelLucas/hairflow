import asyncio
from hairflow import logger

from hairflow.core.database import AsyncSessionLocal

from hairflow.modules.operations.services.hairdressers.creator_service import CreatorService as HairdresserCreatorService
from hairflow.modules.operations.services.products.creator_service import CreatorService as ProductCreatorService
from hairflow.modules.accounts.services.users.creator_service import CreatorService as UserCreatorService


PRODUCTS = [
    {
        'description': 'Corte Cabelo',
        'price': 35.0,
        'process_time': 1800
    },
    {
        'description': 'Tintura de cabelo',
        'price': 87.3,
        'process_time': 3600
    },
    {
        'description': 'Alisamento capilar',
        'price': 150.0,
        'process_time': 5400
    },
]

HAIRDRESSER = [
    {
        'name': 'Leila Cabeleleila',
        'start_time_work_at': 8,
        'end_time_work_at': 18,
        'start_time_rest_at': 12,
        'end_time_rest_at': 13,
    }
]

USERS = [
    {
        'name': 'John Doe',
        'username': 'john.doe',
        'email': 'john.doe@hairflow.com',
        'password': 'Senha@123',
        'phone': '(14) 98877 3344',
    }
]


class Seeds:
    async def run(self):
        async with AsyncSessionLocal() as session:
            hairdresser_service = HairdresserCreatorService(session=session)
            product_service = ProductCreatorService(session=session)
            user_service = UserCreatorService(session=session)

            try:
                logger.info(f'Criando produtos ...')
                for product in PRODUCTS:
                    await product_service(params=product)

                logger.info(f'Produtos criado com sucesso!')

                logger.info(f'Criando cabelereiros(as) ...')
                for hairdresser in HAIRDRESSER:
                    await hairdresser_service(params=hairdresser)

                logger.info(f'Cabelereiros(as) criado com sucesso!')

                logger.info(f'Criando clientes ...')
                for cliente in USERS:
                    await user_service(params=cliente)

                logger.info(f'Clientes criado com sucesso!')
                await session.commit()
            except Exception as e:
                await session.rollback()
                logger.error(f'Erro ao processar Seed: {str(e)}')
                raise e


if __name__ == '__main__':
    seed = Seeds()
    asyncio.run(seed.run())

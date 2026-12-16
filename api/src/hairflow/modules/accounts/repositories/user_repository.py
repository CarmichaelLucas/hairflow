from hairflow import logger

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from hairflow.modules.accounts.domain.user_domain import UserDomain
from hairflow.modules.accounts.factories.user_factory import UserFactory
from hairflow.core.models import User


class UserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.factory = UserFactory()

    async def save(self, entity: UserDomain) -> UserDomain:
        try:
            model = User(
                name=entity.name,
                username=entity.username,
                password=entity.password,
                email=entity.email,
                phone=entity.phone
            )

            self.session.add(model)
            await self.session.commit()
            await self.session.refresh(model)

            return self.factory.model_to_entity(model=model)
        except Exception as e:
            logger.error(f'Erro ao criar cliente: {str(e)}')
            raise

    async def get_by_email(self, email: str) -> UserDomain:
        try:
            stmt = (
                select(
                    User.id,
                    User.name,
                    User.username,
                    User.email,
                    User.phone
                )
                .where(
                    User.email == email,
                )
            )
            result = await self.session.execute(stmt)
            model = result.first() or None

            if not model:
                raise Exception(f'Cliente não encontrado para o email: {email}')

            return self.factory.model_to_entity(model=model)
        except Exception as e:
            logger.error(f'Erro ao localizar cliente: {str(e)}')
            raise

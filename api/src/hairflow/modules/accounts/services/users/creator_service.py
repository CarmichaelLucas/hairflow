from hairflow import logger

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow.core.security import hash_password
from hairflow.modules.accounts.domain.user_domain import UserDomain
from hairflow.modules.accounts.repositories.user_repository import UserRepository


class CreatorService:
    def __init__(self, session: AsyncSession) -> None:
        self.user_repository = UserRepository(session=session)

    async def __call__(self, params: dict) -> UserDomain:
        try:
            user = await self.__get_user_by_email(email=params.get('email'))

            if user:
                raise Exception(f'Este e-mail: {user.email} já esta em uso!')

            return await self.__save_user(params=params)
        except Exception as e:
            logger.error(f'User::CreatorServiceError: {str(e)}')

    async def __save_user(self, params: dict) -> UserDomain:
        entity = UserDomain(
            name=params.get('name'),
            username=params.get('username'),
            password=hash_password(password=params.get('password')),
            email=params.get('email'),
            phone=params.get('phone')
        )

        return await self.user_repository.save(entity=entity)

    async def __get_user_by_email(self, email: str) -> UserDomain:
        try:
            return await self.user_repository.get_by_email(email=email)
        except Exception as _e:
            return None

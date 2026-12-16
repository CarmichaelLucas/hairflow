from hairflow import logger

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow.modules.accounts.domain.user_domain import UserDomain
from hairflow.modules.accounts.repositories.user_repository import UserRepository


class ListerService:
    def __init__(self, session: AsyncSession) -> None:
        self.user_repository = UserRepository(session=session)

    async def __call__(self, email: str) -> UserDomain:
        try:
            return await self.__get_user_by_email(email=email)
        except Exception as e:
            logger.error(f'User::ListerServiceError: {str(e)}')
            raise

    async def __get_user_by_email(self, email: str) -> UserDomain:
        return await self.user_repository.get_by_email(email=email)

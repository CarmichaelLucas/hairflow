from hairflow.core.models import User
from hairflow.modules.accounts.domain.user_domain import UserDomain


class UserFactory:
    def model_to_entity(self, model: User) -> UserDomain:
        return UserDomain(
            id=model.id,
            name=model.name,
            username=model.username,
            email=model.email,
            phone=model.phone
        )

from dataclasses import dataclass, field, asdict


@dataclass
class CreateUserRequest:
    name: str = field(init=True)
    username: str = field(init=True)
    password: str = field(init=True)
    email: str = field(init=True)
    phone: str = field(init=True)

    def dict(self):
        return {k: str(v) for k, v in asdict(self).items()}


@dataclass
class UserResponse:
    id: int = None
    name: str = None
    username: str = None
    email: str = None
    phone: str = None

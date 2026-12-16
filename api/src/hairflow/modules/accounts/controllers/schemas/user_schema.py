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
    id: int
    name: str
    username: str
    email: str
    phone: str

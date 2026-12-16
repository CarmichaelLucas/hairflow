from dataclasses import dataclass


@dataclass
class UserDomain:
    id: int = None
    name: str = None
    username: str = None
    password: str = None
    email: str = None
    phone: str = None

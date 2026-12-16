from dataclasses import dataclass


@dataclass
class UserDomain:
    name: str
    username: str
    email: str
    phone: str
    id: int = None
    password: str = None

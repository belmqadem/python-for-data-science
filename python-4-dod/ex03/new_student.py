import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """Generate a random string of 15 lowercase letters."""
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """A student with a generated login and a random ID."""

    name: str
    surname: str
    active: bool = True
    login: str = field(init=False)
    id: str = field(default_factory=generate_id, init=False)

    def __post_init__(self) -> None:
        """Build the login from the name and surname."""
        self.login = self.name[0].upper() + self.surname.lower()


if __name__ == '__main__':
    pass

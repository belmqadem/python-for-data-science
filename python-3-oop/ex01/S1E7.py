from S1E9 import Character


class Baratheon(Character):
    """A class representing a character from Baratheon family."""

    def __init__(
        self,
        first_name: str,
        is_alive=True,
    ):
        """Constructor of Baratheon class."""
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"

    def __str__(self):
        """String representation of Baratheon character."""
        return f"Vector: {self.family_name, self.eyes, self.hairs}"

    def __repr__(self) -> str:
        """Official string representation of Baratheon character."""
        return f"Vector: {self.family_name, self.eyes, self.hairs}"

    def die(self):
        """Method to set is_alive to false."""
        self.is_alive = False


class Lannister(Character):
    """A class representing a character from Lannister family"""

    def __init__(
        self,
        first_name: str,
        is_alive=True,
    ):
        """Constructor of Lannister class."""
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"

    def __str__(self):
        """String representation of Lannister character."""
        return f"Vector: {self.family_name, self.eyes, self.hairs}"

    def __repr__(self) -> str:
        """Official string representation of Lannister character."""
        return f"Vector: {self.family_name, self.eyes, self.hairs}"

    @classmethod
    def create_lannister(cls, first_name: str, is_alive=True):
        """Class method to create a Lannister character."""
        return cls(first_name, is_alive)

    def die(self):
        """Method to set is_alive to false."""
        self.is_alive = False


if __name__ == "__main__":
    pass

from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """A king descending from both Baratheon and Lannister families."""

    @property
    def eyes(self) -> str:
        """Color of the king's eyes."""
        return vars(self)["eyes"]

    @eyes.setter
    def eyes(self, color: str):
        """Change the color of the king's eyes."""
        vars(self)["eyes"] = color

    @property
    def hairs(self) -> str:
        """Color of the king's hairs."""
        return vars(self)["hairs"]

    @hairs.setter
    def hairs(self, color: str):
        """Change the color of the king's hairs."""
        vars(self)["hairs"] = color

    def set_eyes(self, color: str):
        """Set the color of the king's eyes."""
        self.eyes = color

    def set_hairs(self, color: str):
        """Set the color of the king's hairs."""
        self.hairs = color

    def get_eyes(self) -> str:
        """Return the color of the king's eyes."""
        return self.eyes

    def get_hairs(self) -> str:
        """Return the color of the king's hairs."""
        return self.hairs


if __name__ == "__main__":
    pass

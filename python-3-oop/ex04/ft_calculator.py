class calculator:
    """A calculator class that performs arithmetic operations on a list."""

    @staticmethod
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        """Method to calculate the dot product of two vectors."""
        print(f"Dot product is: {sum(x * y for x, y in zip(V1, V2))}")

    @staticmethod
    def add_vec(V1: list[float], V2: list[float]) -> None:
        """Method to add two vectors."""
        res = [float(x) + float(y) for x, y in zip(V1, V2)]
        print(f"Add Vector is : {res}")

    @staticmethod
    def sous_vec(V1: list[float], V2: list[float]) -> None:
        """Method to subtract two vectors."""
        res = [float(x) - float(y) for x, y in zip(V1, V2)]
        print(f"Sous Vector is : {res}")

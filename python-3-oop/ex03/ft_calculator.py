class calculator:
    """A calculator class that performs arithmetic operations on a list."""

    def __init__(self, values: list):
        """Constructor of calculator class."""
        self.values = values

    def __add__(self, object) -> None:
        """Method to add a number to each element in the values list."""
        self.values = [x + object for x in self.values]
        print(self.values)

    def __mul__(self, object) -> None:
        """Method to multiply each element in the values list by a number."""
        self.values = [x * object for x in self.values]
        print(self.values)

    def __sub__(self, object) -> None:
        """Method to subtract a number from each element in the values list."""
        self.values = [x - object for x in self.values]
        print(self.values)

    def __truediv__(self, object) -> None:
        """Method to divide each element in the values list by a number."""
        if object == 0:
            print("Error: Division by zero is not allowed.")
            return
        self.values = [x / object for x in self.values]
        print(self.values)

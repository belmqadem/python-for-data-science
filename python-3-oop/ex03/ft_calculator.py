class calculator:
    """A calculator class that performs arithmetic operations on a list of values."""
    def __init__(self, values: list):
        self.values = values

    def __add__(self, object) -> None:
        # your code here
        self.values = [x + object for x in self.values]
        print(self.values)

    def __mul__(self, object) -> None:
        # your code here
        self.values = [x * object for x in self.values]
        print(self.values)

    def __sub__(self, object) -> None:
        # your code here
        self.values = [x - object for x in self.values]
        print(self.values)

    def __truediv__(self, object) -> None:
        # your code here
        if object == 0:
            print("Error: Division by zero is not allowed.")
            return
        self.values = [x / object for x in self.values]
        print(self.values)

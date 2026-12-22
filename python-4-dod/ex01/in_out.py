def square(x: int | float) -> int | float:
    """Calculate the square of a number."""
    return x ** 2


def pow(x: int | float) -> int | float:
    """Calculate the power of a number."""
    return x ** x


def outer(x: int | float, function) -> object:
    """Return a closure that applies the given function to the last result."""
    count = 0

    def inner() -> float:
        """Apply the function to the last result and return it."""
        nonlocal count, x
        count += 1
        x = function(x)
        return x

    return inner


if __name__ == '__main__':
    pass

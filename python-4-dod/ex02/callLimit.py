from typing import Any


def callLimit(limit: int):
    """Decorator to limit the number of calls to a function."""
    count = 0

    def callLimiter(function):

        def limit_function(*args: Any, **kwds: Any):
            nonlocal count
            if count >= limit:
                print(f"Error: {function} call too many times")
                return None
            count += 1
            return function(*args, **kwds)

        return limit_function

    return callLimiter


if __name__ == '__main__':
    pass

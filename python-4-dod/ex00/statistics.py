from typing import Any


def ft_mean(arr, n) -> float:
    """Calculate the mean of an array."""
    return sum(arr) / n


def ft_percentile(sorted_arr, p) -> float:
    """Calculate the p-th percentile of a sorted array."""
    i = (len(sorted_arr) - 1) * p
    lo = int(i)
    hi = min(lo + 1, len(sorted_arr) - 1)
    return float(sorted_arr[lo] + (sorted_arr[hi] - sorted_arr[lo]) * (i - lo))


def ft_median(sorted_arr, n) -> float:
    """Calculate the median of a sorted array."""
    mid = n // 2
    if n % 2 == 0:
        return (sorted_arr[mid - 1] + sorted_arr[mid]) / 2
    return sorted_arr[mid]


def ft_quartile(sorted_arr) -> list:
    """Calculate the first and third quartiles of a sorted array."""
    return [ft_percentile(sorted_arr, 0.25), ft_percentile(sorted_arr, 0.75)]


def ft_variance(arr, n) -> float:
    """Calculate the variance of an array."""
    mean = ft_mean(arr, n)
    return sum((x - mean) ** 2 for x in arr) / n


def ft_std(arr, n) -> float:
    """Calculate the standard deviation of an array."""
    return ft_variance(arr, n) ** 0.5


def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """Calculate and print statistical measures based on provided arguments."""
    sorted_arr = sorted(args)
    n = len(args)

    for val in kwargs.values():
        if val not in ("mean", "median", "quartile", "var", "std"):
            continue
        if n == 0:
            print("ERROR")
            continue

        if val == "mean":
            print(f"mean: {ft_mean(args, n)}")
        elif val == "median":
            print(f"median: {ft_median(sorted_arr, n)}")
        elif val == "quartile":
            print(f"quartile: {ft_quartile(sorted_arr)}")
        elif val == "var":
            print(f"var: {ft_variance(args, n)}")
        elif val == "std":
            print(f"std: {ft_std(args, n)}")


if __name__ == '__main__':
    ft_statistics(10, 12, 2, name="mean", age="median")
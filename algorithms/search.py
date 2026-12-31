"""
Basic search algorithms for CodeLens AI testing.
"""


def linear_search(items: list[int], target: int) -> int:
    """Return the index of target using linear search."""
    for index, value in enumerate(items):
        if value == target:
            return index

    return -1


def binary_search(items: list[int], target: int) -> int:
    """
    Return the index of target using binary search.

    The input list must be sorted in ascending order.
    """
    left = 0
    right = len(items) - 1

    while left <= right:
        middle = (left + right) // 2

        if items[middle] == target:
            return middle

        if items[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return -1

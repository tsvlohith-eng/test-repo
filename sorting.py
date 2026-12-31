"""
Basic sorting algorithms for CodeLens AI testing.
"""


def bubble_sort(items: list[int]) -> list[int]:
    """Return a sorted copy using bubble sort."""
    result = items.copy()

    for i in range(len(result)):
        for j in range(0, len(result) - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = (
                    result[j + 1],
                    result[j],
                )

    return result


def insertion_sort(items: list[int]) -> list[int]:
    """Return a sorted copy using insertion sort."""
    result = items.copy()

    for i in range(1, len(result)):
        key = result[i]
        j = i - 1

        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = key

    return result

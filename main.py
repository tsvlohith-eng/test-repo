"""
CogniCare - CodeLens AI Integration Test

A harmless Python entry point for testing
read-only repository inspection.
"""


def greet(name: str) -> str:
    """Return a simple greeting."""
    return f"Hello, {name}! Welcome to CogniCare."


def calculate_average(numbers: list[float]) -> float:
    """Calculate the average of a list of numbers."""
    if not numbers:
        return 0.0

    return sum(numbers) / len(numbers)


def main() -> None:
    print(greet("CodeLens AI"))

    scores = [80, 85, 90, 95, 100]

    average = calculate_average(scores)

    print(f"Sample scores: {scores}")
    print(f"Average score: {average:.2f}")


if __name__ == "__main__":
    main()

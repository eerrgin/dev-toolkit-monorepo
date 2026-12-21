"""Calculate a class average with basic validation."""
def average(scores: list[float]) -> float:
    if not scores:
        raise ValueError("at least one score is required")
    return sum(scores) / len(scores)

if __name__ == "__main__":
    print(f"Average: {average([75, 82, 91]):.1f}")

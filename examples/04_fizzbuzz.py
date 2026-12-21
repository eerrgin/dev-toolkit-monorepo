"""Print FizzBuzz values for a positive range."""
def fizzbuzz(limit: int) -> list[str]:
    if limit < 1:
        raise ValueError("limit must be positive")
    result = []
    for number in range(1, limit + 1):
        label = ("Fizz" if number % 3 == 0 else "") + ("Buzz" if number % 5 == 0 else "")
        result.append(label or str(number))
    return result

if __name__ == "__main__":
    print("\n".join(fizzbuzz(30)))

"""A deterministic guessing-game function (input is supplied by caller)."""
def check_guess(secret: int, guess: int) -> str:
    if not 1 <= secret <= 100:
        raise ValueError("secret must be from 1 to 100")
    if guess < secret:
        return "too low"
    if guess > secret:
        return "too high"
    return "correct"

if __name__ == "__main__":
    print(check_guess(42, 40))

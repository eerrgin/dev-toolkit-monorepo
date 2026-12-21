"""Count words in a short text sample."""
from collections import Counter
import re

def count_words(text: str) -> Counter[str]:
    return Counter(word.casefold() for word in re.findall(r"\w+", text))

if __name__ == "__main__":
    print(count_words("Learn Python, learn by building."))

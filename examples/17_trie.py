"""Store words and ask whether a prefix exists."""
from structures.trie import Trie

if __name__ == "__main__":
    words = Trie()
    for word in ["code", "coder", "coding"]:
        words.insert(word)
    print(words.has_prefix("cod"))
    print(words.contains("coder"))

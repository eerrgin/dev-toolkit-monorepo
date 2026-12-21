import unittest
from commands.text import normalize_whitespace, reverse_words, character_counts, remove_diacritics, words
class TextCommandTests(unittest.TestCase):
 def test_whitespace(self): self.assertEqual(normalize_whitespace(" a\n  b "),"a b")
 def test_reverse_words(self): self.assertEqual(reverse_words("one two"),"two one")
 def test_counts(self): self.assertEqual(character_counts("aba"),{"a":2,"b":1})
 def test_diacritics(self): self.assertEqual(remove_diacritics("café"),"cafe")
 def test_words(self): self.assertEqual(words("hi, there!"),["hi","there"])
if __name__=="__main__": unittest.main()

import unittest
from structures.trie import Trie
class TrieTests(unittest.TestCase):
 def test_insert_and_contains(self):
  trie=Trie(); trie.insert("python"); self.assertTrue(trie.contains("Python")); self.assertFalse(trie.contains("py"))
 def test_prefix(self):
  trie=Trie(); trie.insert("programming"); self.assertTrue(trie.has_prefix("pro")); self.assertFalse(trie.has_prefix("xyz"))
if __name__=="__main__": unittest.main()

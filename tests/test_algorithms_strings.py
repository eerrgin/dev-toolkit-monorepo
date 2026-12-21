import unittest
from algorithms.anagrams import are_anagrams
from algorithms.palindrome import is_palindrome
from algorithms.strings import longest_common_prefix,run_length_encode
from algorithms.two_sum import two_sum
class StringAlgorithmTests(unittest.TestCase):
 def test_anagram(self): self.assertTrue(are_anagrams("Dormitory","Dirty room"))
 def test_palindrome(self): self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))
 def test_prefix(self): self.assertEqual(longest_common_prefix(["flower","flow","flight"]),"fl")
 def test_runs(self): self.assertEqual(run_length_encode("aaabb"),[("a",3),("b",2)])
 def test_two_sum(self): self.assertEqual(two_sum([2,7,11],9),(0,1))
if __name__=="__main__": unittest.main()

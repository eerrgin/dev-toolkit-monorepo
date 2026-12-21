import unittest
from algorithms.searching import binary_search, linear_search
class SearchTests(unittest.TestCase):
 def test_linear_found(self): self.assertEqual(linear_search([4,2,8],2),1)
 def test_linear_missing(self): self.assertEqual(linear_search([1],9),-1)
 def test_binary_found(self): self.assertEqual(binary_search([1,3,5,7],5),2)
 def test_binary_missing(self): self.assertEqual(binary_search([],1),-1)
if __name__=="__main__": unittest.main()

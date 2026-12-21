import unittest
from algorithms.sorting import bubble_sort, insertion_sort, selection_sort
class SortingTests(unittest.TestCase):
 def test_bubble(self):
  data=[4,1,3]; self.assertIs(bubble_sort(data),data); self.assertEqual(data,[1,3,4])
 def test_insertion_empty(self): self.assertEqual(insertion_sort([]),[])
 def test_selection_duplicates(self): self.assertEqual(selection_sort([2,1,2]),[1,2,2])
if __name__=="__main__": unittest.main()

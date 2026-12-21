import unittest
from structures.binary_tree import BinarySearchTree
class TreeTests(unittest.TestCase):
 def test_inorder_is_sorted(self):
  tree=BinarySearchTree()
  for value in [5,2,8,1,3]: tree.insert(value)
  self.assertEqual(list(tree.inorder()),[1,2,3,5,8])
 def test_empty_tree(self): self.assertEqual(list(BinarySearchTree().inorder()),[])
if __name__=="__main__": unittest.main()

import unittest
from structures.linked_list import LinkedList
class LinkedListTests(unittest.TestCase):
 def test_append_and_iteration(self):
  values=LinkedList(); values.append(3); values.append(5); self.assertEqual(list(values),[3,5]); self.assertEqual(len(values),2)
 def test_empty(self): self.assertEqual(list(LinkedList()),[])
if __name__=="__main__": unittest.main()

import unittest
from structures.stack import Stack
class StackTests(unittest.TestCase):
 def test_lifo(self):
  stack=Stack(); stack.push(1); stack.push(2); self.assertEqual(stack.pop(),2); self.assertEqual(stack.pop(),1)
 def test_peek(self):
  stack=Stack(); stack.push("x"); self.assertEqual(stack.peek(),"x"); self.assertEqual(len(stack),1)
 def test_empty_pop(self):
  with self.assertRaises(IndexError): Stack().pop()
if __name__=="__main__": unittest.main()

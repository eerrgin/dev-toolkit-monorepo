import unittest
from structures.queue import Queue
class QueueTests(unittest.TestCase):
 def test_fifo(self):
  queue=Queue(); queue.enqueue("a"); queue.enqueue("b"); self.assertEqual(queue.dequeue(),"a"); self.assertEqual(queue.dequeue(),"b")
 def test_empty(self):
  with self.assertRaises(IndexError): Queue().dequeue()
if __name__=="__main__": unittest.main()

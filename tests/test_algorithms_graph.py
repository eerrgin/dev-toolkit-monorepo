import unittest
from algorithms.graph import breadth_first_search,depth_first_search
class GraphAlgorithmTests(unittest.TestCase):
 def setUp(self): self.graph={"a":["b","c"],"b":["d"],"c":[],"d":[]}
 def test_breadth_first(self): self.assertEqual(breadth_first_search(self.graph,"a"),["a","b","c","d"])
 def test_depth_first(self): self.assertEqual(depth_first_search(self.graph,"a"),["a","b","d","c"])
 def test_unknown_start(self): self.assertEqual(breadth_first_search({},"x"),["x"])
if __name__=="__main__": unittest.main()

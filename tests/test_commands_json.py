import unittest
from commands.json_tools import get_path, loads, pretty
class JsonCommandTests(unittest.TestCase):
 def test_loads(self): self.assertEqual(loads('{"x": 2}'),{"x":2})
 def test_pretty_round_trip(self): self.assertEqual(loads(pretty({"x":1})),{"x":1})
 def test_nested_path(self): self.assertEqual(get_path({"a":{"b":3}},"a.b"),3)
 def test_missing_path(self): self.assertIsNone(get_path({},"x.y"))
if __name__=="__main__": unittest.main()

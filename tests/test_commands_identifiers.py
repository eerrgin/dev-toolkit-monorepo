import unittest
from commands.identifiers import new_id,stable_id
class IdentifierTests(unittest.TestCase):
 def test_random_ids_differ(self): self.assertNotEqual(new_id(),new_id())
 def test_stable_id_repeats(self): self.assertEqual(stable_id("dns","example.test"),stable_id("dns","example.test"))
 def test_bad_namespace(self):
  with self.assertRaises(ValueError): stable_id("unknown","x")
if __name__=="__main__": unittest.main()

import unittest
from commands.urls import add_query,query_dict,split_url
class UrlCommandTests(unittest.TestCase):
 def test_split(self): self.assertEqual(split_url("https://example.test/a").scheme,"https")
 def test_repeated_query(self): self.assertEqual(query_dict("x=1&x=2")["x"],["1","2"])
 def test_add_query(self): self.assertIn("page=2",add_query("https://example.test",**{"page":"2"}))
if __name__=="__main__": unittest.main()

import unittest
from commands.hashing import digest_text, verify_text
class HashingTests(unittest.TestCase):
 def test_sha256_known_value(self): self.assertEqual(digest_text("abc"),"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
 def test_verify(self): self.assertTrue(verify_text("abc",digest_text("abc")))
 def test_unknown_algorithm(self):
  with self.assertRaises(ValueError): digest_text("x","not-a-hash")
if __name__=="__main__": unittest.main()

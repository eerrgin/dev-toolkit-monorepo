import unittest
from commands.bytes_tools import format_bytes
from commands.collections import chunked,unique
from commands.slugs import slugify
from commands.validation import require_range
class MiscCommandTests(unittest.TestCase):
 def test_bytes(self): self.assertEqual(format_bytes(1024),"1.0 KiB")
 def test_chunked(self): self.assertEqual(chunked([1,2,3],2),[[1,2],[3]])
 def test_unique_order(self): self.assertEqual(unique([2,1,2]),[2,1])
 def test_slug(self): self.assertEqual(slugify("Hello, World!"),"hello-world")
 def test_range(self): self.assertEqual(require_range(3,1,5),3)
if __name__=="__main__": unittest.main()

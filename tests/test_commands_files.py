import tempfile
import unittest
from pathlib import Path
from commands.files import read_text,write_text
class FileCommandTests(unittest.TestCase):
 def test_write_and_read(self):
  with tempfile.TemporaryDirectory() as folder:
   path=Path(folder)/"nested"/"note.txt"; self.assertEqual(write_text(path,"hello"),5); self.assertEqual(read_text(path),"hello")
if __name__=="__main__": unittest.main()

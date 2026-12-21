import unittest
from commands.csv_tools import read_rows, write_rows
class CsvCommandTests(unittest.TestCase):
 def test_round_trip(self):
  rows=[{"name":"Ada","age":36}]
  self.assertEqual(read_rows(write_rows(rows,["name","age"])),[{"name":"Ada","age":"36"}])
 def test_header_only(self): self.assertEqual(read_rows("name,age\n"),[])
if __name__=="__main__": unittest.main()

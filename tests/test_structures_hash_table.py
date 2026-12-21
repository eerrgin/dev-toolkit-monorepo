import unittest
from structures.hash_table import HashTable
class HashTableTests(unittest.TestCase):
 def test_set_and_get(self):
  table=HashTable(2); table.set("key",4); self.assertEqual(table.get("key"),4)
 def test_update_does_not_grow(self):
  table=HashTable(); table.set("x",1); table.set("x",2); self.assertEqual(len(table),1); self.assertEqual(table.get("x"),2)
 def test_missing_default(self): self.assertEqual(HashTable().get("missing",7),7)
if __name__=="__main__": unittest.main()

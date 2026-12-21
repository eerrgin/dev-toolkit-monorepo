import unittest
from commands.dates import parse_date,parse_datetime
class DateCommandTests(unittest.TestCase):
 def test_date(self): self.assertEqual(parse_date("2026-01-02").day,2)
 def test_datetime_utc_suffix(self): self.assertEqual(parse_datetime("2026-01-02T03:04:05Z").utcoffset().total_seconds(),0)
if __name__=="__main__": unittest.main()

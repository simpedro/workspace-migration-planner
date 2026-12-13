import unittest

from app import plan
class TestDemo(unittest.TestCase):
    def test_dedup(self):
        r=plan([{'group':'A','email':'a@example.com'},{'group':'a','email':'A@example.com'},{'group':'B','email':'a@example.com'},{'group':'A','email':''}]); self.assertEqual(len(r['memberships']),2); self.assertEqual(len(r['skipped']),2)

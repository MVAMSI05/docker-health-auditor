import unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from audit import summarize
class AuditTests(unittest.TestCase):
    def test_unhealthy(self):
        self.assertEqual(summarize({'Name':'/a','State':{'Status':'running','Health':{'Status':'unhealthy'}}})[-1],'CHECK')
    def test_healthy(self):
        self.assertEqual(summarize({'Name':'/b','State':{'Status':'running','Health':{'Status':'healthy'}}})[-1],'OK')

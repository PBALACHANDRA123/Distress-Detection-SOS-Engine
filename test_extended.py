import unittest
from main import contains, review
class Extended(unittest.TestCase):
    def test_casefold(self): self.assertTrue(contains('ABC','abc'))
    def test_empty(self): self.assertFalse(contains('abc',''))
    def test_overlap(self): self.assertTrue(contains('aaaaab','aaab'))
    def test_unrelated(self): self.assertFalse(review('The meeting starts at nine.'))

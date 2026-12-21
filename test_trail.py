import unittest
from trail import can_join


class TrailTests(unittest.TestCase):
    def test_empty(self):
        self.assertFalse(can_join(0))

    def test_open(self):
        self.assertTrue(can_join(1))

    def test_overbooked(self):
        self.assertFalse(can_join(-1))

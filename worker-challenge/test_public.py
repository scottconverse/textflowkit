import unittest
from integer_math import round_ratio, combine_congruences, merge_half_open, count_joint_hits


class PublicTests(unittest.TestCase):
    def test_rounding(self):
        self.assertEqual(round_ratio(7, 2), 4)
        self.assertEqual(round_ratio(-7, 2), -4)

    def test_crt(self):
        self.assertEqual(combine_congruences(2, 3, 3, 5), (8, 15))

    def test_intervals(self):
        self.assertEqual(merge_half_open([(1, 4), (3, 6), (10, 12)]), [(1, 6), (10, 12)])

    def test_count(self):
        self.assertEqual(count_joint_hits([(1, 10)], [(0, 3)]), 3)


if __name__ == '__main__':
    unittest.main()

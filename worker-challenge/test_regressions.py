import unittest
from math import gcd

from integer_math import combine_congruences, count_joint_hits, merge_half_open, round_ratio


class RoundRatioRegressionTests(unittest.TestCase):
    def test_ties_go_to_even_in_both_directions(self):
        cases = [(1, 2, 0), (3, 2, 2), (5, 2, 2), (7, 2, 4),
                 (-1, 2, 0), (-3, 2, -2), (-5, 2, -2), (-7, 2, -4)]
        for numerator, denominator, expected in cases:
            with self.subTest(numerator=numerator, denominator=denominator):
                self.assertEqual(round_ratio(numerator, denominator), expected)

    def test_ordinary_nearest_integer(self):
        self.assertEqual(round_ratio(2, 3), 1)
        self.assertEqual(round_ratio(1, 3), 0)
        self.assertEqual(round_ratio(-2, 3), -1)
        self.assertEqual(round_ratio(-1, 3), 0)
        self.assertEqual(round_ratio(0, 10**100), 0)

    def test_huge_exact_values(self):
        denominator = 2 * 10**100 + 2
        numerator = 10**100 + 1
        self.assertEqual(round_ratio(numerator, denominator), 0)
        self.assertEqual(round_ratio(numerator + denominator, denominator), 2)
        self.assertEqual(round_ratio(-numerator, denominator), 0)
        # 10**100 is even, so this is a tie below an even integer.
        self.assertEqual(round_ratio(-(2 * 10**100 + 1), 2), -10**100)

    def test_invalid_denominators(self):
        for denominator in (0, -1, -(10**100)):
            with self.subTest(denominator=denominator):
                with self.assertRaises(ValueError):
                    round_ratio(7, denominator)


class CombineCongruencesRegressionTests(unittest.TestCase):
    def test_non_coprime_compatible_moduli(self):
        self.assertEqual(combine_congruences(1, 4, 3, 6), (3, 12))
        self.assertEqual(combine_congruences(2, 6, 8, 10), (8, 30))
        self.assertEqual(combine_congruences(0, 1, 5, 7), (5, 7))
        self.assertEqual(combine_congruences(4, 4, 2, 2), (2, 4))

    def test_non_coprime_inconsistent_moduli(self):
        self.assertIsNone(combine_congruences(0, 4, 1, 6))
        self.assertIsNone(combine_congruences(1, 2, 0, 2))

    def test_residues_normalized_and_signed(self):
        self.assertEqual(combine_congruences(-1, 5, 3, 7), (13, 35))
        self.assertEqual(combine_congruences(101, 10, -2, 6), (1, 30))
        self.assertEqual(combine_congruences(-5, 1, 0, 1), (0, 1))

    def test_huge_shared_factor(self):
        factor = 10**100 + 1
        modulus_a = 6 * factor
        modulus_b = 10 * factor
        # 1 + 6f*t = 3 + 10f*s with t = 2 + 5k, giving 13f + 1.
        self.assertEqual(combine_congruences(1, modulus_a, 3, modulus_b), (13 * factor + 1, 30 * factor))
        # 1 + 6f*t = 2 + 10f*s would require f to divide 1.
        self.assertIsNone(combine_congruences(1, modulus_a, 2, modulus_b))

    def test_invalid_moduli(self):
        for m, n in ((0, 3), (3, 0), (-2, 3), (3, -10**100)):
            with self.subTest(m=m, n=n):
                with self.assertRaises(ValueError):
                    combine_congruences(0, m, 0, n)


class MergeHalfOpenRegressionTests(unittest.TestCase):
    def test_touching_overlapping_and_empty_intervals(self):
        self.assertEqual(
            merge_half_open([(7, 7), (4, 6), (1, 3), (3, 4), (10, 12), (12, 15), (20, 21)]),
            [(1, 6), (10, 15), (20, 21)],
        )

    def test_nested_interval_does_not_shrink_union(self):
        self.assertEqual(merge_half_open([(0, 100), (10, 20), (50, 60)]), [(0, 100)])
        self.assertEqual(merge_half_open([(10, 20), (0, 100)]), [(0, 100)])

    def test_generator_and_empty_input(self):
        self.assertEqual(merge_half_open((item for item in [])), [])
        self.assertEqual(merge_half_open(iter([(5, 8), (1, 2)])), [(1, 2), (5, 8)])

    def test_negative_endpoints(self):
        self.assertEqual(merge_half_open([(-5, -3), (-10, -5), (-2, -1)]), [(-10, -3), (-2, -1)])
        self.assertEqual(merge_half_open([(0, 1), (-1, 0)]), [(-1, 1)])

    def test_reversed_interval_rejected_even_when_nested(self):
        with self.assertRaises(ValueError):
            merge_half_open([(0, 100), (20, 10)])
        with self.assertRaises(ValueError):
            merge_half_open([(5, 3)])

    def test_input_list_not_mutated(self):
        intervals = [(9, 11), (1, 2), (2, 3)]
        original = list(intervals)
        merge_half_open(intervals)
        self.assertEqual(intervals, original)


class CountJointHitsRegressionTests(unittest.TestCase):
    def test_no_constraints_counts_union(self):
        self.assertEqual(count_joint_hits([(1, 10), (3, 5), (10, 11)], []), 10)
        self.assertEqual(count_joint_hits([], []), 0)

    def test_negative_half_open_union(self):
        self.assertEqual(count_joint_hits([(-10, -5), (-5, -2)], []), 8)
        self.assertEqual(count_joint_hits([(-3, -2), (-1, 0)], [(0, 1)]), 2)
        # Multiples of 2 in [-5, -2) are -4; in [0, 2) it is 0.
        self.assertEqual(count_joint_hits([(-5, -2), (0, 2)], [(0, 2)]), 2)
        # Multiples of 3: -3 is in [-5, -2); nothing in [0, 2).
        self.assertEqual(count_joint_hits([(-5, -2), (0, 2)], [(-1, 3)]), 1)

    def test_shared_factors_use_full_solution_set(self):
        # x = 9 + 12k is compatible with both congruences.
        self.assertEqual(count_joint_hits([(0, 30)], [(1, 4), (3, 6)]), 3)
        self.assertEqual(count_joint_hits([(0, 30)], [(2, 4), (1, 6)]), 0)
        self.assertEqual(count_joint_hits([(0, 100)], [(2, 6), (8, 10), (1, 15)]), 0)
        self.assertEqual(count_joint_hits([(0, 100)], [(-5, 1)]), 100)

    def test_nested_intervals_and_generators(self):
        intervals = (item for item in [(0, 100), (10, 20), (20, 25), (-20, 20)])
        congruences = (item for item in [(0, 7)])
        self.assertEqual(count_joint_hits(intervals, congruences), 18)

    def test_huge_interval_and_modulus(self):
        base = 10**100
        self.assertEqual(count_joint_hits([(-base, 3 * base)], [(base + 1, 20 * base)]), 0)
        self.assertEqual(
            count_joint_hits([(-3 * base, 3 * base + 1)], [(2 * base, 2 * base)]),
            3,
        )

    def test_validation_happens_even_on_zero_result(self):
        for intervals in ([(0, 1), (4, 1)], [(0, 1)], []):
            with self.subTest(intervals=intervals):
                with self.assertRaises(ValueError):
                    count_joint_hits(intervals, [(0, 2), (1, 2)])
        with self.assertRaises(ValueError):
            count_joint_hits([(5, 3)], [])
        with self.assertRaises(ValueError):
            count_joint_hits([(0, 1)], [(0, 0)])
        with self.assertRaises(ValueError):
            count_joint_hits([], [(0, -3)])

    def test_one_shot_generators_are_validated(self):
        def intervals():
            yield (0, 2)
            yield (3, 1)

        def congruences():
            yield (0, 2)
            yield (1, 2)

        with self.assertRaises(ValueError):
            count_joint_hits(intervals(), congruences())

    def test_input_lists_not_mutated(self):
        intervals = [(9, 10), (0, 5)]
        congruences = [(1, 2), (0, 3)]
        interval_copy = list(intervals)
        congruence_copy = list(congruences)
        count_joint_hits(intervals, congruences)
        self.assertEqual(intervals, interval_copy)
        self.assertEqual(congruences, congruence_copy)


if __name__ == '__main__':
    unittest.main()

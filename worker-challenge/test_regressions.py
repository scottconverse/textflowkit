import math
import unittest
from integer_math import round_ratio, combine_congruences, merge_half_open, count_joint_hits


def hits_brute(intervals, congruences):
    points = set()
    for start, stop in intervals:
        points.update(range(start, stop))
    return sum(all(x % m == r % m for r, m in congruences) for x in points)


class RoundRatioRegressions(unittest.TestCase):
    def test_ties_go_to_even_for_both_signs(self):
        for q in (-4, -2, 0, 2, 4, 6):
            self.assertEqual(round_ratio(2 * q + 1, 2), q)
            self.assertEqual(round_ratio(-(2 * q + 1), 2), q)
        self.assertEqual(round_ratio(0, 2), 0)
        self.assertEqual(round_ratio(-1, 2), 0)
        self.assertEqual(round_ratio(-3, 2), -2)
        self.assertEqual(round_ratio(5, 2), 2)
        self.assertEqual(round_ratio(-5, 2), -2)

    def test_non_ties_and_huge_integers_are_exact(self):
        self.assertEqual(round_ratio(10, 3), 3)
        self.assertEqual(round_ratio(-10, 3), -3)
        self.assertEqual(round_ratio(11, 3), 4)
        self.assertEqual(round_ratio(-11, 3), -4)
        huge = 10 ** 120
        self.assertEqual(round_ratio(3 * huge + 1, 3), huge)
        self.assertEqual(round_ratio(-(3 * huge + 1), 3), -huge)
        self.assertEqual(round_ratio(2 * huge + 1, 2), huge)
        self.assertEqual(round_ratio(-(2 * huge + 3), 2), -(huge + 2))
        self.assertEqual(round_ratio(-(3 * huge + 2), 3), -(huge + 1))

    def test_invalid_denominator(self):
        for d in (0, -1, -10 ** 100):
            with self.assertRaises(ValueError):
                round_ratio(1, d)

    def test_brute_force_against_reference(self):
        for d in range(1, 16):
            for n in range(-6 * d - 1, 6 * d + 2):
                quotient, remainder = divmod(n, d)
                if 2 * remainder == d:
                    expected = quotient if quotient % 2 == 0 else quotient + 1
                elif 2 * remainder > d:
                    expected = quotient + 1
                else:
                    expected = quotient
                self.assertEqual(round_ratio(n, d), expected)
        for n in range(-10, 11):
            self.assertEqual(round_ratio(n, 1), n)


class CombineRegressions(unittest.TestCase):
    def test_coprime_and_unnormalized_residues(self):
        self.assertEqual(combine_congruences(2, 3, 3, 5), (8, 15))
        self.assertEqual(combine_congruences(-7, 10, 11, 21), (53, 210))
        for x in range(53, 210, 210):
            self.assertEqual(x % 10, 3)
            self.assertEqual(x % 21, 11)

    def test_non_coprime_compatible_shared_factors(self):
        self.assertEqual(combine_congruences(1, 6, 5, 9), (23, 18))
        self.assertEqual(combine_congruences(2, 4, 6, 8), (6, 8))
        self.assertEqual(combine_congruences(23, 6, 5, 9), (5, 18))
        self.assertEqual(combine_congruences(0, 6, 3, 9), (12, 18))
        self.assertEqual(combine_congruences(-1, 6, 1, 15), (29, 30))

    def test_non_coprime_incompatible_and_modulus_one(self):
        self.assertIsNone(combine_congruences(0, 4, 1, 6))
        self.assertIsNone(combine_congruences(2, 4, 3, 6))
        self.assertIsNone(combine_congruences(1, 6, 2, 9))
        self.assertEqual(combine_congruences(10 ** 100, 1, -3, 7), (4, 7))
        self.assertEqual(combine_congruences(0, 1, 0, 1), (0, 1))
        self.assertEqual(combine_congruences(5, 1, 9, 1), (0, 1))

    def test_validation_and_huge_shared_factor(self):
        for m, n in ((0, 1), (1, 0), (-1, 1), (1, -1)):
            with self.assertRaises(ValueError):
                combine_congruences(0, m, 0, n)
        p = 10 ** 100 + 1
        self.assertEqual(combine_congruences(0, p, p, p), (0, p))
        self.assertIsNone(combine_congruences(1, p, 2, p))

    def test_brute_force_against_reference(self):
        for m in range(1, 9):
            for n in range(1, 9):
                for a in range(-2 * m, 2 * m + 1):
                    for b in range(-2 * n, 2 * n + 1):
                        matches = [x for x in range(-m * n, m * n + 1)
                                   if x % m == a % m and x % n == b % m]
                        result = combine_congruences(a, m, b, n)
                        if not matches:
                            self.assertIsNone(result)
                        else:
                            lcm = m * n // math.gcd(m, n)
                            self.assertEqual(result, (matches[0] % lcm, lcm))


class MergeRegressions(unittest.TestCase):
    def test_touching_merge_and_empty_discard(self):
        self.assertEqual(merge_half_open([(0, 2), (2, 4), (4, 4), (5, 6)]), [(0, 4), (5, 6)])
        self.assertEqual(merge_half_open([(9, 9)]), [])

    def test_nested_interval_does_not_shrink_union(self):
        self.assertEqual(merge_half_open([(0, 10), (2, 3)]), [(0, 10)])
        self.assertEqual(merge_half_open([(2, 3), (0, 10)]), [(0, 10)])
        self.assertEqual(merge_half_open([(0, 10), (2, 12), (4, 6)]), [(0, 12)])
        self.assertEqual(merge_half_open([(0, 10), (-5, 12), (2, 3), (11, 12)]), [(-5, 12)])

    def test_reversed_rejected_even_when_nested(self):
        with self.assertRaises(ValueError):
            merge_half_open([(0, 10), (5, 4)])
        with self.assertRaises(ValueError):
            merge_half_open([(-10, 10), (-3, -5)])

    def test_generator_and_negative_endpoints(self):
        self.assertEqual(merge_half_open((x for x in [(2, 5), (-3, 0), (0, 2)])), [(-3, 5)])
        self.assertEqual(merge_half_open([]), [])
        self.assertEqual(merge_half_open([(-10 ** 100, -10 ** 100 + 1)]), [(-10 ** 100, -10 ** 100 + 1)])

    def test_does_not_mutate_input(self):
        source = [(4, 5), (0, 2)]
        merge_half_open(source)
        self.assertEqual(source, [(4, 5), (0, 2)])


class CountRegressions(unittest.TestCase):
    def test_union_counts_each_integer_once(self):
        self.assertEqual(count_joint_hits([(0, 3), (2, 6)], []), 6)
        self.assertEqual(count_joint_hits(iter([(0, 3), (2, 6)]), [(1, 2)]), 3)

    def test_negative_half_open_and_huge_nested_endpoints(self):
        huge = 10 ** 120
        self.assertEqual(count_joint_hits([(-5, 2), (-10, huge)], [(1, 2)]), (huge + 10) // 2)
        self.assertEqual(count_joint_hits([(-1, 1)], []), 2)
        self.assertEqual(count_joint_hits([(-4, -2)], [(1, 2)]), 1)

    def test_shared_factor_constraints(self):
        self.assertEqual(count_joint_hits([(0, 100)], [(1, 6), (5, 9)]), 6)
        self.assertEqual(count_joint_hits([(0, 100)], [(0, 4), (1, 6)]), 0)
        self.assertEqual(count_joint_hits([(3, 4)], [(0, 2), (1, 3)]), 0)
        self.assertEqual(count_joint_hits([(-100, 0)], [(1, 4), (1, 6)]), 9)
        self.assertEqual(count_joint_hits([(5, 6)], [(5, 6), (5, 6)]), 1)

    def test_validation_even_on_empty_union_or_early_inconsistency(self):
        bad_cases = [
            ([(1, 0)], []),
            ([(0, 5), (3, 1)], []),
            ([], [(0, 0)]),
            ([], [(0, -2)]),
            ([(0, 3)], [(0, 4), (1, 6), (0, 0)]),
            ([(0, 3)], [(0, 4), (1, 6), (0, -2)]),
            ([], [(0, 1), (0, 0)]),
        ]
        for intervals, congruences in bad_cases:
            with self.assertRaises(ValueError):
                count_joint_hits(intervals, congruences)
        with self.assertRaises(ValueError):
            count_joint_hits(iter([(1, 0)]), [(0, 4), (1, 6)])

    def test_mismatched_generator_pairs_fail(self):
        with self.assertRaises(ValueError):
            list(merge_half_open(iter([(1, 2, 3)])))
        with self.assertRaises(TypeError):
            combine_congruences(1, 2, 3, 4, 5)
        with self.assertRaises(ValueError):
            list(merge_half_open([(1, 2, 3)]))
        with self.assertRaises(ValueError):
            count_joint_hits([(0, 10)], [(0, 2, 3)])
        with self.assertRaises(ValueError):
            count_joint_hits(iter([(0, 10, 20)]), [])

    def test_huge_moduli_and_boundaries(self):
        p = 10 ** 80
        q = 10 ** 80 + 1
        self.assertEqual(count_joint_hits([(0, p * q)], [(0, p), (0, q)]), 1)
        self.assertEqual(count_joint_hits([(p * q, p * q)], [(3, p)]), 0)
        self.assertEqual(count_joint_hits([(-p - 1, -p + 1)], [(1, p)]), 1)
        self.assertEqual(count_joint_hits([(-p - 1, -p + 1)], []), 2)
        self.assertEqual(count_joint_hits([(-1, 0)], []), 1)

    def test_matches_brute_force_on_small_cases(self):
        cases = [
            ([(0, 7), (7, 9)], [(5, 3)]),
            ([(-9, 4), (-1, 6)], [(-10, 4), (0, 6)]),
            ([(-4, 1), (2, 5)], [(1, 4)]),
            ([(-7, 8)], [(0, 6), (0, 9)]),
            ([(5, 5), (0, 4), (2, 6)], [(1, 2), (1, 3)]),
        ]
        for intervals, congruences in cases:
            self.assertEqual(count_joint_hits(intervals, congruences), hits_brute(intervals, congruences))


if __name__ == '__main__':
    unittest.main()

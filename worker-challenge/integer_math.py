from math import gcd


def round_ratio(numerator, denominator):
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    quotient, remainder = divmod(numerator, denominator)
    twice = 2 * remainder
    if twice > denominator or (twice == denominator and quotient & 1):
        quotient += 1
    return quotient


def combine_congruences(a, m, b, n):
    if m <= 0 or n <= 0:
        raise ValueError("moduli must be positive")
    common = gcd(m, n)
    difference = b - a
    if difference % common:
        return None
    lcm = m * (n // common)
    return (a + m * ((difference // common) * pow(m // common, -1, n // common))) % lcm, lcm


def merge_half_open(intervals):
    checked = []
    for start, stop in intervals:
        if start > stop:
            raise ValueError("reversed interval")
        if start < stop:
            checked.append((start, stop))
    checked.sort()
    merged = []
    for start, stop in checked:
        if merged and start <= merged[-1][1]:
            if stop > merged[-1][1]:
                merged[-1] = (merged[-1][0], stop)
        else:
            merged.append((start, stop))
    return merged


def count_joint_hits(intervals, congruences):
    residue, modulus = 0, 1
    consistent = True
    for next_residue, next_modulus in congruences:
        if next_modulus <= 0:
            raise ValueError("moduli must be positive")
        if consistent:
            combined = combine_congruences(residue, modulus, next_residue, next_modulus)
            if combined is None:
                consistent = False
            else:
                residue, modulus = combined
    merged = merge_half_open(intervals)
    if not consistent:
        return 0
    return sum((stop - residue) // modulus - (start - residue) // modulus
               for start, stop in merged)

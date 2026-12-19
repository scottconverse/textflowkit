from math import gcd


def round_ratio(numerator, denominator):
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    quotient, remainder = divmod(numerator, denominator)
    doubled = remainder - (denominator - remainder)
    if doubled > 0 or (doubled == 0 and quotient % 2):
        return quotient + 1
    return quotient


def combine_congruences(a, m, b, n):
    if m <= 0 or n <= 0:
        raise ValueError("moduli must be positive")
    common = gcd(m, n)
    if (b - a) % common:
        return None
    modulus = m // common * n
    step = (b - a) // common * pow(m // common, -1, n // common)
    quotient, _ = divmod(step, n // common)
    residue = (a + m * (step - n // common * quotient)) % modulus
    return residue, modulus


def merge_half_open(intervals):
    merged = []
    for start, stop in sorted(intervals):
        if start > stop:
            raise ValueError("reversed interval")
        if start == stop:
            continue
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], stop))
        else:
            merged.append((start, stop))
    return merged


def count_joint_hits(intervals, congruences):
    merged = merge_half_open(intervals)
    constraints = list(congruences)
    for residue, modulus in constraints:
        if modulus <= 0:
            raise ValueError("moduli must be positive")

    residue, modulus = 0, 1
    for next_residue, next_modulus in constraints:
        combined = combine_congruences(residue, modulus, next_residue, next_modulus)
        if combined is None:
            return 0
        residue, modulus = combined

    total = 0
    for start, stop in merged:
        total += (stop - residue - 1) // modulus - (start - residue - 1) // modulus
    return total

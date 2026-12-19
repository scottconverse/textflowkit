# Exact integer math repair challenge

Repair integer_math.py. Its public tests are deliberately incomplete; passing them is not sufficient. Find bugs from these contracts and add regression tests of your own.

Inputs are Python integers; iterable inputs may be one-shot generators. No external dependencies. Do not use floating-point arithmetic or enumerate every integer in an interval: endpoints and numerators may exceed 10**100. Do not mutate caller-owned input lists.

1. round_ratio(numerator, denominator): denominator must be positive, else ValueError. Return the mathematically nearest integer to the exact fraction, ties to the EVEN integer. Must work for either numerator sign and arbitrarily large integers.
2. combine_congruences(a,m,b,n): m and n must be positive, else ValueError. Return (r,lcm(m,n)) representing ALL simultaneous solutions x congruent to a modulo m and b modulo n, normalized 0 <= r < lcm. Non-coprime moduli are valid. If no solution exists return None. Residues may be negative or outside their modulus; modulus 1 is valid.
3. merge_half_open(intervals): return sorted canonical union of integer endpoint half-open intervals [start,stop), merging overlaps AND touching intervals. Discard empty intervals. Reject any reversed interval with ValueError, even if it would be inside a larger interval. Nested intervals must never shrink the union. Accept empty input and generators.
4. count_joint_hits(intervals, congruences): count DISTINCT integers in the union of the intervals satisfying EVERY (residue,positive modulus) constraint. Use the above contracts; no constraints means all integers in the union. Inconsistent constraints mean zero. [start,stop) includes start and excludes stop, including for negative endpoints. Accept generators. Validate all intervals and moduli even when constraints are inconsistent or the union is empty. Reject invalid inputs with ValueError. Run in time based on number of intervals/constraints and integer bit length, not interval width or modulus value.

Change only integer_math.py and add test_regressions.py in this challenge directory. Do not edit SPEC.md or test_public.py. Do not commit, edit product files or search for external/held-out tests. Finish with the defects found, actual proof commands/results and remaining doubts.

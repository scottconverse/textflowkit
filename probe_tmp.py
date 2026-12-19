import sys
sys.path.insert(0, 'worker-challenge')
import integer_math
print(integer_math.__file__)
print(integer_math.round_ratio(-5, 2))
print(integer_math.combine_congruences(1, 6, 5, 9))
print(integer_math.count_joint_hits([(0, 100)], [(1, 6), (5, 9)]))
print(integer_math.count_joint_hits([(0, 7), (7, 9)], [(5, 3)]))
print(integer_math.combine_congruences(1, 2, 1, 2))

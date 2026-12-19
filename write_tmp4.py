from pathlib import Path
path = Path('worker-challenge/integer_math.py')
t = path.read_text(encoding='utf-8')
marker = 'def combine_congruences(a, m, b, n):'
tail = t[t.index('def merge_half_open(intervals):'):]
new = ('def combine_congruences(a, m, b, n):' + chr(10) +
'    if m <= 0 or n <= 0:' + chr(10) +
'        raise ValueError("moduli must be positive")' + chr(10) +
'    common = gcd(m, n)' + chr(10) +
'    difference = b - a' + chr(10) +
'    if difference % common:' + chr(10) +
'        return None' + chr(10) +
'    lcm = m * (n // common)' + chr(10) +
'    return (a + m * ((difference // common) * pow(m // common, -1, n // common))) % lcm, lcm' + chr(10) + chr(10) + chr(10))
path.write_text(t[:t.index(marker)] + new + tail, encoding='utf-8')

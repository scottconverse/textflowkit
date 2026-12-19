from pathlib import Path
text = Path('worker-challenge/integer_math.py').read_text(encoding='utf-8')
marker = 'def combine_congruences(a, m, b, n):'
tail_marker = 'def merge_half_open(intervals):'
block = chr(10).join([
    marker,
    '    if m <= 0 or n <= 0:',
    '        raise ValueError("moduli must be positive")',
    '    common = gcd(m, n)',
    '    difference = b - a',
    '    if difference % common:',
    '        return None',
    '    reduced = n // common',
    '    inverse = pow(m // common, -1, reduced)',
    '    modulus = m * reduced',
    '    return (a + m * (difference // common) * inverse) % modulus, modulus',
]) + chr(10) + chr(10) + chr(10)
Path('worker-challenge/integer_math.py').write_text(text[:text.index(marker)] + block + text[text.index(tail_marker):], encoding='utf-8')

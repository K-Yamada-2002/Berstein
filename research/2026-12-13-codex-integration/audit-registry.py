"""Verify the inward rounding and overlap of the Dec 13 integration."""
import ast
import json
from fractions import Fraction
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCALE = 10**65
IDS = (
    'selective10-sharp-20261212', 'keep3-eighths-20261212',
    'eight-letter-20261213', 'palindrome13-20261213',
    'palindrome11-20261213', 'ten-letter-20261213',
    'nine-letter-20261213', 'two-periods-20261213',
    'selective-pair-20261213', 'successor-ranges-20261213',
    'reachable-covers-20261213',
)

def enclose(node):
    if isinstance(node, ast.Constant) and type(node.value) is int:
        return Fraction(node.value), Fraction(node.value)
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
        and node.func.id == 'sqrt' and len(node.args) == 1 and not node.keywords
        and isinstance(node.args[0], ast.Constant) and type(node.args[0].value) is int
        and node.args[0].value >= 0):
        u = isqrt(node.args[0].value * SCALE**2)
        return Fraction(u, SCALE), Fraction(u + 1, SCALE)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        lo, hi = enclose(node.operand)
        return -hi, -lo
    if isinstance(node, ast.BinOp):
        a, b = enclose(node.left)
        c, d = enclose(node.right)
        if isinstance(node.op, ast.Add):
            return a + c, b + d
        if isinstance(node.op, ast.Sub):
            return a - d, b - c
        if isinstance(node.op, ast.Div) and c * d > 0:
            c, d = 1/d, 1/c
        elif not isinstance(node.op, ast.Mult):
            raise ValueError('Unknown operator or divisor containing zero')
        corners = [s*t for s in (a, b) for t in (c, d)]
        return min(corners), max(corners)
    raise ValueError(f'Unexpected term: {ast.dump(node)}')

def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    data = json.loads((ROOT/'data/intervals.json').read_text())['intervals']
    rows = {r['id']: r for r in data}
    reach = Fraction(rows['adaptive-selective10-20261212']['lower'])
    for i in IDS:
        row = rows[i]
        report = json.loads((ROOT/row['verification']['report_path']).read_text())
        assert row['status'] == 'verified' and report['closure']['failures'] == 0
        assert row['lower'] == report['lower_inward_decimal']
        assert Fraction(row['upper']) == Fraction(report['upper'])
        lower, upper = Fraction(row['lower']), Fraction(row['upper'])
        a, b = enclose(ast.parse(report['lower_exact'], mode='eval').body)
        unit = Fraction(1, 10**len(row['lower'].split('.')[1]))
        assert lower-unit < a <= b < lower
        assert lower < reach < upper
        reach = lower
        print(f"{i}: [{row['lower']}, {row['upper']}]")
    assert reach == Fraction('4.343892032320643313')

if __name__ == '__main__':
    main()

import math
import string
import itertools
from hypothesis import strategies as st


def _mfirst(expr):
    total = 0
    for term in expr.split('+'):
        p = 1
        for d in term.split('*'):
            p *= int(d)
        total += p
    return total


def _ltr(expr):
    v = int(expr[0])
    for i in range(1, len(expr), 2):
        op = expr[i]
        d = int(expr[i + 1])
        if op == '+':
            v += d
        else:
            v *= d
    return v


EXAMPLES = [
    "1+2*3+4\n11\n",
    "1+2*3+4\n13\n",
    "3\n3\n",
    "1+2*3+4\n9\n",
    "9*9*9*9*9*9*9*9*9\n387420489\n",
    "1+1\n2\n",
    "0*5+3\n3\n",
    "9+9*9+9*9+9*9+9*9\n333\n",
    "2+3*4+5*6+7*8+9*1\n999999999\n",
    "7\n0\n",
]


@st.composite
def _gen(draw):
    k = draw(st.one_of(st.integers(2, 9), st.integers(1, 9)))
    digit_st = st.one_of(st.sampled_from("0123456789"), st.sampled_from("19"), st.sampled_from("23456789"))
    digits = [draw(digit_st) for _ in range(k)]
    ops = [draw(st.sampled_from("+*")) for _ in range(k - 1)]
    expr = digits[0]
    for o, d in zip(ops, digits[1:]):
        expr += o + d
    m = _mfirst(expr)
    l = _ltr(expr)
    choice = draw(st.integers(0, 5))
    if choice == 0:
        ans = m
    elif choice == 1:
        ans = l
    elif choice == 2:
        ans = draw(st.integers(0, 999999999))
    elif choice == 3:
        ans = draw(st.sampled_from([m + 1, max(0, m - 1), l + 1, max(0, l - 1)]))
    elif choice == 4:
        ans = draw(st.integers(0, 100))
    else:
        ans = draw(st.sampled_from([m, l]))
    ans = min(max(ans, 0), 999999999)
    return expr + "\n" + str(ans) + "\n"


def inputs():
    return _gen()

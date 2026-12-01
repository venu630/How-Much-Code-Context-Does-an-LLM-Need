import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "1-(2+3-4+5)\n",
    "1-(2+3+4)\n",
    "1-(2+3)\n",
    "1+2\n",
    "9-9\n",
    "(1+2)\n",
    "((1-2))\n",
    "9-(9-(9-(9-9)))\n",
    "1-2-3-4-5-6-7-8-9-1-2-3-4-5-6-7-8-9-1-2-3-4-5\n",
    "0-(1+(2-3)-((4+5)-6))+7-(8-9)\n",
]

MAX_LEN = 60


@st.composite
def _expr(draw, budget, depth):
    # returns an <expr> string (no outer parens necessarily) of length <= budget (budget >= 3)
    max_terms = max(2, min(8, (budget + 1) // 2))
    k = draw(st.integers(min_value=2, max_value=max_terms))
    remaining = budget - (2 * k - 1)  # minimum length using all digits
    parts = []
    for idx in range(k):
        term = str(draw(st.integers(min_value=0, max_value=9)))
        # try making a parenthesized sub-expression: needs at least 5 chars "(a+b)" -> extra 4
        if depth < 4 and remaining >= 4 and draw(st.integers(min_value=0, max_value=2)) == 0:
            extra = draw(st.integers(min_value=4, max_value=min(remaining, 25)))
            # sub expression with budget 1+extra-2 chars inside parens
            inner_budget = 1 + extra - 2
            wraps = 1
            if inner_budget >= 5 and draw(st.integers(min_value=0, max_value=6)) == 0:
                wraps = 2
                inner_budget -= 2
            sub = draw(_expr(inner_budget, depth + 1))
            term = "(" * wraps + sub + ")" * wraps
            remaining -= (len(term) - 1)
        parts.append(term)
    ops = [draw(st.sampled_from("+-")) for _ in range(k - 1)]
    s = parts[0]
    for o, p in zip(ops, parts[1:]):
        s += o + p
    return s


@st.composite
def _input(draw):
    budget = draw(st.sampled_from([3, 5, 7, 11, 15, 20, 30, 40, 50, MAX_LEN - 2]))
    s = draw(_expr(budget, 0))
    if draw(st.integers(min_value=0, max_value=7)) == 0:
        s = "(" + s + ")"
    if len(s) > 200:
        s = "1+2"
    return s + "\n"


def inputs():
    return _input()

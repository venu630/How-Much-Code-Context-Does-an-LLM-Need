# MASK_UNREACHABLE
import string
import itertools
import math
from hypothesis import strategies as st

EXAMPLES = [
    "000\n",
    "0.0\n",
    "...\n",
    "(1.1)\n",
    "0-1.\n",
    "1\n",
    ".\n",
    "1111111111*1.\n",
    "(1+1)*(10-1)+.1.\n",
    "((1+10)*(11-1))-1..01*.\n",
    ".....\n",
    "1+1-1*1+1-1*1+1-1*1+1-1*1+1-1*1+1-1*1+1-1*1+1-1*1+1-1*1+1-1*1+1-1*1+1-1*1+1-1*1+1-1*1+1-1*1+1-1*1\n",
]


@st.composite
def _number(draw):
    L = draw(st.integers(1, 10))
    return "".join(draw(st.lists(st.sampled_from("01"), min_size=L, max_size=L)))


@st.composite
def _expr(draw, budget):
    # returns an expression string per the BNF
    if budget <= 1 or draw(st.integers(0, 3)) == 0:
        return draw(_number())
    kind = draw(st.integers(0, 2))
    op = draw(st.sampled_from("+-*"))
    left = draw(_expr(budget // 2))
    right = draw(_expr(budget // 2))
    if kind == 0:
        return "(" + left + op + right + ")"
    return left + op + right


@st.composite
def _formula(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        L = draw(st.integers(1, 30))
        s = "".join(draw(st.lists(st.sampled_from("01+-*()."), min_size=L, max_size=L)))
        # limit dots to 5
        out = []
        dots = 0
        for c in s:
            if c == ".":
                if dots >= 5:
                    c = "1"
                else:
                    dots += 1
            out.append(c)
        return "".join(out)
    budget = draw(st.integers(1, 16))
    s = draw(_expr(budget))
    ndots = draw(st.integers(0, 5))
    maxlen = 60 if ndots <= 3 else 40
    if len(s) > maxlen:
        s = draw(_number())
    chars = list(s)
    if ndots > 0:
        positions = draw(st.lists(st.integers(0, len(chars) - 1), min_size=0,
                                  max_size=ndots, unique=True))
        for p in positions:
            chars[p] = "."
    return "".join(chars)


def inputs():
    return _formula().map(lambda s: s + "\n")

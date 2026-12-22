import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "0101\n1100001\n",
    "101010101\n010101010\n",
    "11111111\n00000000\n",
    "0\n0\n",
    "0\n1\n",
    "1\n1\n",
    ("01" * 100) + "\n" + ("10" * 100) + "\n",
    ("0" * 200) + "\n" + ("1" * 200) + "\n",
    ("0011" * 50) + "\n" + ("0110" * 50) + "\n",
    ("01101001" * 25) + "\n1\n",
]


@st.composite
def _binstr(draw):
    mode = draw(st.integers(0, 4))
    n = draw(st.integers(1, 200))
    if mode == 0:
        return "".join(draw(st.lists(st.sampled_from("01"), min_size=n, max_size=n)))
    if mode == 1:
        c = draw(st.sampled_from("01"))
        return c * n
    if mode == 2:
        start = draw(st.integers(0, 1))
        return "".join(str((start + k) % 2) for k in range(n))
    if mode == 3:
        pat = "".join(draw(st.lists(st.sampled_from("01"), min_size=1, max_size=6)))
        return (pat * (n // len(pat) + 1))[:n]
    # runs
    runs = draw(st.lists(st.integers(1, 20), min_size=1, max_size=20))
    c = draw(st.integers(0, 1))
    s = []
    for r in runs:
        s.append(str(c) * r)
        c ^= 1
    res = "".join(s)[:200]
    return res if res else "0"


@st.composite
def _inp(draw):
    a = draw(_binstr())
    b = draw(_binstr())
    return a + "\n" + b + "\n"


def inputs():
    return _inp()

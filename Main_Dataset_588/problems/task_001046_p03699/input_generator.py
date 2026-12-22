import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(vals):
    return str(len(vals)) + "\n" + "".join(f"{v}\n" for v in vals)


EXAMPLES = [
    "3\n5\n10\n15\n",
    "3\n10\n10\n15\n",
    "3\n10\n20\n30\n",
    "1\n10\n",
    "1\n1\n",
    "1\n100\n",
    _fmt([100] * 100),
    _fmt([100] * 99 + [1]),
    _fmt([i for i in range(1, 101)]),
    _fmt([5, 5, 5, 5, 20, 30]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    mode = draw(st.integers(min_value=0, max_value=4))
    if mode == 0:
        vals = draw(st.lists(st.integers(1, 100), min_size=n, max_size=n))
    elif mode == 1:
        vals = draw(st.lists(st.sampled_from([10 * k for k in range(1, 11)]), min_size=n, max_size=n))
    elif mode == 2:
        mult = st.sampled_from([10 * k for k in range(1, 11)])
        other = st.integers(1, 100)
        vals = draw(st.lists(st.one_of(mult, mult, mult, other), min_size=n, max_size=n))
    elif mode == 3:
        vals = draw(st.lists(st.sampled_from([5, 15, 25, 50, 95, 100, 10]), min_size=n, max_size=n))
    else:
        v = draw(st.integers(1, 100))
        vals = [v] * n
    return _fmt(vals)


def inputs():
    return _gen()

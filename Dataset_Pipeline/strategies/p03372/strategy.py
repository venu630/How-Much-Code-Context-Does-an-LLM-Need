import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(C, xs, vs):
    lines = [f"{len(xs)} {C}"]
    for x, v in zip(xs, vs):
        lines.append(f"{x} {v}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 20\n2 80\n9 120\n16 1\n",
    "3 20\n2 80\n9 1\n16 120\n",
    "1 100000000000000\n50000000000000 1\n",
    "15 10000000000\n400000000 1000000000\n800000000 1000000000\n1900000000 1000000000\n2400000000 1000000000\n2900000000 1000000000\n3300000000 1000000000\n3700000000 1000000000\n3800000000 1000000000\n4000000000 1000000000\n4100000000 1000000000\n5200000000 1000000000\n6600000000 1000000000\n8000000000 1000000000\n9300000000 1000000000\n9700000000 1000000000\n",
    "2 3\n1 1\n2 1\n",
    _fmt(201, list(range(1, 201)), [1000000000] * 200),
    _fmt(10**14, [i * (10**14 // 201) for i in range(1, 201)], [10**9 - i for i in range(200)]),
    "4 100\n10 1\n30 1\n70 1\n90 1\n",
    "2 100000000000000\n1 1000000000\n99999999999999 1000000000\n",
]


@st.composite
def _gen(draw):
    if draw(st.integers(0, 9)) == 0:
        n = 1
    else:
        n = draw(st.integers(2, 200))
    kind = draw(st.integers(0, 2))
    if kind == 0:
        C = draw(st.integers(n + 1, max(n + 1, 3 * n + 10)))
    elif kind == 1:
        C = draw(st.integers(n + 1, 10**6))
    else:
        C = draw(st.integers(max(n + 1, 2), 10**14))
    xs = draw(st.lists(st.integers(1, C - 1), min_size=n, max_size=n, unique=True))
    xs.sort()
    vkind = draw(st.integers(0, 3))
    if vkind == 0:
        vs = draw(st.lists(st.integers(1, 100), min_size=n, max_size=n))
    elif vkind == 1:
        vs = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    elif vkind == 2:
        vs = [10**9] * n
    else:
        v = draw(st.integers(1, 10**9))
        vs = [v] * n
    return _fmt(C, xs, vs)


def inputs():
    return _gen()

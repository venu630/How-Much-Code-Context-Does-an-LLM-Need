import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, m, a):
    return f"{n} {m}\n" + " ".join(map(str, a)) + "\n"


EXAMPLES = [
    "5 3\n10 14 19 34 33\n",
    "9 14\n1 3 5 110 24 21 34 5 3\n",
    "9 73\n67597 52981 5828 66249 75177 64141 40773 79105 16076\n",
    "1 1\n100000\n",
    "2 3\n1 1\n",
    "2 4\n5 7\n",
    "3 8\n100 1 1\n",
    "4 6\n100000 100000 100000 100000\n",
    _fmt(200, 39999, [((i * 7919) % 100000) + 1 for i in range(200)]),
    _fmt(200, 40000, [100000 - i for i in range(200)]),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 30), st.integers(1, 200)))
    mode = draw(st.integers(0, 9))
    nn = n * n
    if mode <= 6 and n >= 2:
        # non-square M: k^2 + r, 1 <= r <= 2k
        k = draw(st.integers(1, n - 1))
        r = draw(st.integers(1, 2 * k))
        m = min(k * k + r, nn)
        if m == nn:
            m = nn - 1
    elif mode == 7:
        k = draw(st.integers(1, n))
        m = k * k
    else:
        m = draw(st.integers(1, nn))
    small = draw(st.booleans())
    if small:
        elem = st.integers(1, 10)
    else:
        elem = st.integers(1, 100000)
    a = draw(st.lists(elem, min_size=n, max_size=n))
    return _fmt(n, m, a)


def inputs():
    return _gen()

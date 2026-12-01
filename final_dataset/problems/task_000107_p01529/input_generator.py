import math
import string
import itertools
from hypothesis import strategies as st

MAXW = 10**10


def _fmt(ws):
    return "%d\n%s\n" % (len(ws), " ".join(str(x) for x in ws))


EXAMPLES = [
    "3\n1 2 3\n",
    "6\n9876543210 9876543210 9876543210 9876543210 9876543210 9876543210\n",
    "10\n127 131 137 139 149 151 157 163 167 173\n",
    "2\n1 1\n",
    "2\n10000000000 1\n",
    _fmt([1] * 200),
    _fmt([MAXW] * 200),
    _fmt(list(range(200, 0, -1))),
    _fmt([MAXW if i % 2 == 0 else 1 for i in range(199)]),
    _fmt([(i * 37) % 7 + 1 for i in range(150)]),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 8), st.integers(2, 30), st.integers(2, 200)))
    mode = draw(st.sampled_from(
        ["small", "full", "equal", "inc", "dec", "alt", "mid", "valley"]))
    if mode == "small":
        ws = draw(st.lists(st.integers(1, 5), min_size=n, max_size=n))
    elif mode == "full":
        ws = draw(st.lists(st.integers(1, MAXW), min_size=n, max_size=n))
    elif mode == "mid":
        ws = draw(st.lists(st.integers(1, 1000), min_size=n, max_size=n))
    elif mode == "equal":
        v = draw(st.sampled_from([1, 7, MAXW, draw(st.integers(1, MAXW))]))
        ws = [v] * n
    elif mode == "inc":
        ws = sorted(draw(st.lists(st.integers(1, 10**6), min_size=n, max_size=n)))
    elif mode == "dec":
        ws = sorted(draw(st.lists(st.integers(1, 10**6), min_size=n, max_size=n)), reverse=True)
    elif mode == "alt":
        big = draw(st.integers(100, MAXW))
        small = draw(st.integers(1, 50))
        noise = draw(st.lists(st.integers(0, 10), min_size=n, max_size=n))
        ws = [(big if i % 2 == 0 else small) + noise[i] for i in range(n)]
        ws = [min(MAXW, x) for x in ws]
    else:  # valley
        vals = draw(st.lists(st.integers(1, 10**4), min_size=n, max_size=n))
        vals.sort()
        left = vals[0::2]
        right = vals[1::2]
        ws = left[::-1] + right
        if draw(st.booleans()):
            ws = [10**4 + 1 - x for x in ws]
    return _fmt(ws)


def inputs():
    return _gen()

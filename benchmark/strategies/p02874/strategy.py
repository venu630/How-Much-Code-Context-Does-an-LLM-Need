import math
import string
import itertools
from hypothesis import strategies as st

MAXV = 10**9


def _fmt(iv):
    return str(len(iv)) + "\n" + "".join(f"{a} {b}\n" for a, b in iv)


EXAMPLES = [
    "4\n4 7\n1 4\n5 8\n2 5\n",
    "4\n1 20\n2 19\n3 18\n4 17\n",
    "10\n457835016 996058008\n456475528 529149798\n455108441 512701454\n455817105 523506955\n457368248 814532746\n455073228 459494089\n456651538 774276744\n457667152 974637457\n457293701 800549465\n456580262 636471526\n",
    "2\n1 1\n1 1\n",
    "2\n1 1\n1000000000 1000000000\n",
    "2\n1 1000000000\n1 1000000000\n",
    "3\n1 2\n2 3\n3 3\n",
    _fmt([(i + 1, MAXV - i) for i in range(200)]),
    _fmt([((i * 7919) % 50 + 1, (i * 7919) % 50 + 1 + (i * 31) % 60) for i in range(200)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 200))
    hi = draw(st.sampled_from([3, 10, 50, 1000, 10**6, MAXV]))
    mode = draw(st.sampled_from(["generic", "points", "nested", "mixed"]))
    iv = []
    for i in range(n):
        if mode == "points":
            a = draw(st.integers(1, hi))
            b = a if draw(st.booleans()) else draw(st.integers(a, hi))
        elif mode == "nested":
            c = (hi + 1) // 2
            a = draw(st.integers(1, c))
            b = draw(st.integers(max(a, c), hi))
        else:
            a = draw(st.integers(1, hi))
            b = draw(st.integers(1, hi))
            if a > b:
                a, b = b, a
        iv.append((a, b))
    return _fmt(iv)


def inputs():
    return _gen()

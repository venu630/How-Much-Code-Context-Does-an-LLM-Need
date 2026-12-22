import math
import string
import itertools
from hypothesis import strategies as st

LIM = 2 ** 62
MAXX = 2 ** 63 - 1


def _apply(vals, q, x, s, t):
    out = []
    for v in vals:
        if q == 1:
            if v >= x:
                v = (v + s) * t
        else:
            if v <= x:
                v -= s
                if v < 0:
                    v = -((-v) // t)
                else:
                    v //= t
        out.append(v)
    return out


def _fmt(n, L, R, A, qs):
    lines = ["%d %d %d %d" % (n, len(qs), L, R), " ".join(map(str, A))]
    for q in qs:
        lines.append("%d %d %d %d" % q)
    return "\n".join(lines) + "\n"


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 6), st.integers(2, 60), st.integers(1, 200)))
    small = draw(st.booleans())
    if small:
        A = draw(st.lists(st.integers(-20, 20), min_size=n, max_size=n))
    else:
        A = draw(st.lists(st.one_of(st.integers(-10**9, 10**9), st.integers(-100, 100)),
                          min_size=n, max_size=n))
    Qt = draw(st.integers(1, 30))
    cur = list(A)
    qs = []
    for _ in range(Qt):
        q = draw(st.sampled_from([1, 2]))
        mode = draw(st.integers(0, 3))
        if mode == 0:
            base = draw(st.sampled_from(cur))
            x = base + draw(st.integers(-3, 3))
        elif mode == 1:
            x = draw(st.integers(0, 30))
        elif mode == 2:
            x = draw(st.integers(0, 10**9))
        else:
            x = draw(st.integers(0, MAXX))
        x = max(0, min(MAXX, x))
        s = draw(st.one_of(st.integers(1, 5), st.integers(1, 10**9)))
        t = draw(st.one_of(st.integers(1, 4), st.integers(1, 10**9)))
        nxt = _apply(cur, q, x, s, t)
        if all(abs(v) <= LIM for v in nxt):
            qs.append((q, x, s, t))
            cur = nxt
    if not qs:
        q = (2, 0, 1, 1) if all(v > 0 for v in cur) else (1, MAXX, 1, 1)
        nxt = _apply(cur, *q)
        qs.append(q)
        cur = nxt
    lmode = draw(st.integers(0, 2))
    if lmode == 0:
        a = draw(st.sampled_from(cur)) + draw(st.integers(-2, 2))
        b = draw(st.sampled_from(cur)) + draw(st.integers(-2, 2))
    elif lmode == 1:
        a = draw(st.integers(-100, 100))
        b = draw(st.integers(-100, 100))
    else:
        a = draw(st.integers(-MAXX, MAXX))
        b = draw(st.integers(-MAXX, MAXX))
    a = max(-MAXX, min(MAXX, a))
    b = max(-MAXX, min(MAXX, b))
    L, R = min(a, b), max(a, b)
    return _fmt(n, L, R, A, qs)


def inputs():
    return _gen()


EXAMPLES = [
    "3 3 3 10\n1 -2 3\n1 2 2 3\n2 20 1 3\n2 1 20 5\n",
    "1 1 0 0\n0\n1 0 1 1\n",
    "2 1 -5 5\n-3 4\n2 3 1 2\n",
    "5 2 -9223372036854775807 9223372036854775807\n1000000000 -1000000000 0 5 5\n1 0 1000000000 2\n2 9223372036854775807 1000000000 1000000000\n",
    "4 3 1 100\n3 3 3 3\n1 3 1 2\n2 7 1 3\n1 2 2 2\n",
    "6 4 -10 10\n-5 -1 0 1 5 10\n2 0 3 2\n1 5 1 1\n2 10 1 4\n1 0 2 3\n",
    "3 2 100 50000000000\n1000000000 999999999 -1000000000\n1 999999999 1 50\n2 1000 7 3\n",
    "8 3 0 0\n-7 -6 -5 -4 4 5 6 7\n2 9223372036854775807 0 1000000000\n2 3 1 2\n1 0 1 1\n",
]

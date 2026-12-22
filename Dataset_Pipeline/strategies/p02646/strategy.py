import math
from hypothesis import strategies as st

LIM = 10**9


def fmt(a, v, b, w, t):
    return f"{a} {v}\n{b} {w}\n{t}\n"


def iter_bound(a, v, b, w):
    # Upper bound on loop iterations before the reference program exits.
    if b < a:
        return 1
    ka = max(0, -(-(LIM - a) // v))
    kb = max(0, -(-(LIM - b) // w))
    return max(ka, kb) + 1


EXAMPLES = [
    "1 2\n3 1\n3\n",
    "1 2\n3 2\n3\n",
    "1 2\n3 3\n3\n",
    "1000000000 1\n-1000000000 1\n1000000000\n",
    "-1000000000 1000000000\n1000000000 1000000000\n1000000000\n",
    "0 1\n1 1\n1\n",
    "999999999 1\n1000000000 1\n1000000000\n",
    "-5 3\n5 1\n5\n",
    "10 7\n-10 2\n2\n",
]


@st.composite
def _gen(draw):
    small = draw(st.booleans())
    if small:
        a = draw(st.integers(-50, 50))
        b = draw(st.integers(-50, 50).filter(lambda x: x != a))
        v = draw(st.integers(1, 20))
        w = draw(st.integers(1, 20))
    else:
        a = draw(st.one_of(st.integers(-LIM, LIM),
                           st.sampled_from([-LIM, LIM, LIM - 1, 0])))
        b = draw(st.one_of(st.integers(-LIM, LIM),
                           st.sampled_from([-LIM, LIM, LIM - 1, 0])))
        if a == b:
            b = a - 1 if a > -LIM else a + 1
        v = draw(st.one_of(st.integers(1, LIM),
                           st.sampled_from([1, LIM, 10**8, 10**7])))
        w = draw(st.one_of(st.integers(1, LIM),
                           st.sampled_from([1, LIM, 10**8, 10**7])))
    t = draw(st.one_of(st.integers(1, 30), st.integers(1, 2000),
                       st.integers(1, LIM), st.just(LIM)))
    if iter_bound(a, v, b, w) > 100000:
        t = min(t, draw(st.integers(1, 2000)))
    return fmt(a, v, b, w, t)


def inputs():
    return _gen()

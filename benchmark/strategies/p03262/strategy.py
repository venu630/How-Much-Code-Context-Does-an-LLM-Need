# MASK_UNREACHABLE
from hypothesis import strategies as st

LIM = 10**9


def _fmt(X, xs):
    return f"{len(xs)} {X}\n" + " ".join(map(str, xs)) + "\n"


EXAMPLES = [
    "3 3\n1 7 11\n",
    "3 81\n33 105 57\n",
    "1 1\n1000000000\n",
    "1 1000000000\n1\n",
    "2 500000000\n1 1000000000\n",
    "5 7\n1 2 3 4 5\n",
    "4 1000000\n3000000 5000000 9000000 999000000\n",
    "3 999999999\n1000000000 999999998 1\n",
]


@st.composite
def _structured(draw):
    d = draw(st.integers(1, 10**5))
    X = draw(st.integers(1, LIM))
    kmin = -((X - 1) // d)
    kmax = (LIM - X) // d
    ks = draw(st.lists(st.integers(kmin, kmax).filter(lambda k: k != 0),
                       unique=True, min_size=1, max_size=60))
    xs = [X + k * d for k in ks]
    return _fmt(X, xs)


@st.composite
def _random(draw):
    hi = draw(st.sampled_from([20, 1000, LIM]))
    X = draw(st.integers(1, hi))
    xs = draw(st.lists(st.integers(1, hi).filter(lambda v: v != X),
                       unique=True, min_size=1, max_size=min(200, hi - 1)))
    return _fmt(X, xs)


def inputs():
    return st.one_of(_structured(), _random())

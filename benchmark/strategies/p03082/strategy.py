# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10**5


def _fmt(n, x, s):
    return f"{n} {x}\n" + " ".join(map(str, s)) + "\n"


EXAMPLES = [
    "2 19\n3 7\n",
    "5 82\n22 11 6 5 13\n",
    "1 1\n1\n",
    "1 100000\n99999\n",
    "3 5\n100000 99999 1\n",
    _fmt(10, 20000, list(range(50000, 50010))),
    _fmt(200, 1000, list(range(1, 201))),
    _fmt(50, 5000, [100000 - i for i in range(50)]),
    "4 7\n7 8 2 3\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    xmax = max(1, min(MAXV, 300000 // (n + 1)))
    x = draw(st.one_of(st.integers(min_value=1, max_value=xmax),
                       st.just(xmax),
                       st.integers(min_value=1, max_value=min(xmax, 50))))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        hi = MAXV
    elif mode == 1:
        hi = max(n, min(MAXV, x + n))
    else:
        hi = max(n, min(MAXV, 2 * n + 5))
    s = draw(st.lists(st.integers(min_value=1, max_value=hi),
                      min_size=n, max_size=n, unique=True))
    return _fmt(n, x, s)


def inputs():
    return _gen()

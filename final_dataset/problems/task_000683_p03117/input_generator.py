from hypothesis import strategies as st

MAXV = 10**9


def _tet(n):
    return n * (n + 1) * (n + 2) // 6


def _clamp(x):
    return max(1, min(MAXV, x))


EXAMPLES = [
    "8 3\n",
    "1 1\n",
    "1 1000000000\n",
    "1000000000 1\n",
    "1000000000 1000000000\n",
    "10 10\n",
    "4 4\n",
    "35 100\n",
    "999999999 123456\n",
    "56 57\n",
]


@st.composite
def _near_tet(draw):
    n = draw(st.integers(min_value=1, max_value=1800))
    d = draw(st.integers(min_value=-n * n, max_value=n * n))
    return _clamp(_tet(n) + d)


def _val():
    return st.one_of(
        st.integers(min_value=1, max_value=30),
        st.integers(min_value=1, max_value=2000),
        st.integers(min_value=1, max_value=MAXV),
        st.integers(min_value=MAXV - 1000, max_value=MAXV),
        _near_tet(),
    )


@st.composite
def _gen(draw):
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        r = draw(_val())
        b = draw(_val())
    elif mode == 1:
        r = draw(_near_tet())
        b = _clamp(r + draw(st.integers(min_value=-500, max_value=500)))
    elif mode == 2:
        r = draw(st.integers(min_value=1, max_value=MAXV))
        b = draw(st.integers(min_value=1, max_value=50))
        if draw(st.booleans()):
            r, b = b, r
    else:
        r = draw(st.integers(min_value=1, max_value=200))
        b = draw(st.integers(min_value=1, max_value=200))
    return f"{r} {b}\n"


def inputs():
    return _gen()

import hypothesis.strategies as st

EXAMPLES = [
    "2 2\n",
    "3 2\n",
    "1 8\n",
    "100000 100000\n",
    "1 1\n",
    "1 2\n",
    "100000 99999\n",
    "99999 100000\n",
    "5 7\n",
    "1 100000\n",
]


@st.composite
def _gen(draw):
    kind = draw(st.integers(0, 9))
    if kind <= 6:
        # close values: |N-M| <= 1, reaches the else branch
        n = draw(st.one_of(st.integers(1, 10), st.integers(1, 100000)))
        d = draw(st.sampled_from([-1, 0, 1]))
        m = n + d
        if m < 1:
            m = 1
        if m > 100000:
            m = 100000
    elif kind == 7:
        n = draw(st.integers(1, 100000))
        m = draw(st.integers(1, 100000))
    else:
        n = draw(st.integers(1, 99998))
        m = draw(st.integers(n + 2, 100000))
        if draw(st.booleans()):
            n, m = m, n
    return f"{n} {m}\n"


def inputs():
    return _gen()

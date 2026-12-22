import hypothesis.strategies as st

EXAMPLES = [
    "1 2\n",
    "1 1\n",
    "2 2\n",
    "3 3\n",
    "10 1\n",
    "1 10\n",
    "5 4\n",
    "7 7\n",
    "2 10\n",
    "4 6\n",
]


@st.composite
def _pair(draw):
    choice = draw(st.integers(0, 3))
    if choice == 0:
        # small, both >= 2 so the skip branch (flagh and flagw) is exercised
        n = draw(st.integers(2, 5))
        m = draw(st.integers(2, 5))
    elif choice == 1:
        # tiny including boundary 1
        n = draw(st.integers(1, 3))
        m = draw(st.integers(1, 3))
    else:
        n = draw(st.integers(1, 10))
        m = draw(st.integers(1, 10))
        # keep grid moderate
        while n + m > 14:
            if n >= m:
                n -= 1
            else:
                m -= 1
    return "%d %d\n" % (n, m)


def inputs():
    return _pair()

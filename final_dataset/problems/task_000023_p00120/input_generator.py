import hypothesis.strategies as st

EXAMPLES = [
    "30 4 5 6\n30 5 5 5\n50 3 3 3 10 10\n49 3 3 3 10 10\n",
    "1 3\n",
    "1000 10 10 10 10 10 10 10 10 10 10 10 10\n",
    "100 3 4 5 6 7 8 9\n",
    "120 3 10 3 10 3 10 3 10 3 10 3 10\n",
    "60 5 5 5 5 5 5\n",
    "200 3 4 5 6 7 8 9 10 3 4 5 6\n",
    "20 3 3\n30 10 3\n80 7 8 9 3 4\n",
    "150 9 3 9 3 9 3 9 3\n",
]


@st.composite
def _dataset(draw):
    n = draw(st.one_of(st.integers(5, 12), st.integers(5, 12), st.integers(7, 12), st.integers(1, 12)))
    rs = draw(st.lists(st.integers(3, 10), min_size=n, max_size=n))
    approx = sum(2 * r for r in rs)
    lo = max(1, int(approx * 0.6))
    hi = min(1000, max(lo, approx + 10))
    w = draw(st.one_of(st.integers(lo, hi), st.integers(1, 1000)))
    return " ".join(map(str, [w] + rs))


@st.composite
def _inputs(draw):
    k = draw(st.integers(1, 50))
    lines = [draw(_dataset()) for _ in range(k)]
    return "\n".join(lines) + "\n"


def inputs():
    return _inputs()

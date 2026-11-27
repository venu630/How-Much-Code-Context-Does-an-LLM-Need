import hypothesis.strategies as st

EXAMPLES = [
    "10 10\n4 2\n2 5\n6 1\n7 3\n6 4\n9 6\n0 8\n4 1\n9 4\n",
    "2 2\n1 1\n",
    "2 2\n0 1\n",
    "3 5\n4 4\n4 4\n",
    "5 3\n2 1\n2 1\n2 1\n2 1\n",
    "100 20\n" + "19 1\n" * 99,
    "6 10000000\n9999999 9999999\n9999999 9999999\n9999999 9999999\n9999999 9999999\n9999999 9999999\n",
    "8 1000\n999 500\n0 999\n500 1\n999 999\n1 1\n998 600\n300 300\n",
    "4 7\n0 6\n0 6\n0 6\n",
]


@st.composite
def _small(draw):
    N = draw(st.integers(2, 150))
    H = draw(st.integers(2, 30))
    lines = [f"{N} {H}"]
    for _ in range(N - 1):
        d = draw(st.one_of(st.integers(0, H - 1), st.just(H - 1), st.just(0)))
        h = draw(st.one_of(st.integers(1, H - 1), st.just(1), st.just(H - 1)))
        lines.append(f"{d} {h}")
    return "\n".join(lines) + "\n"


@st.composite
def _large(draw):
    N = draw(st.integers(2, 120))
    H = draw(st.integers(40, 10**7))
    lo = max(1, H // 20)
    lines = [f"{N} {H}"]
    for _ in range(N - 1):
        d = draw(st.one_of(st.integers(0, H - 1), st.just(H - 1)))
        h = draw(st.one_of(st.integers(lo, H - 1), st.just(H - 1)))
        lines.append(f"{d} {h}")
    return "\n".join(lines) + "\n"


def inputs():
    return st.one_of(_small(), _large())

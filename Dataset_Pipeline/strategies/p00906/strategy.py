# MASK_UNREACHABLE
from hypothesis import strategies as st

SAMPLE = """5 4 1 3 2 0
0 1 2 0 1
5 7 1 3 2 1
0 1 2 0 1
5 13 1 3 2 11
0 1 2 0 1
5 5 2 0 1 100
0 1 2 0 1
6 6 0 2 3 1000
0 1 2 0 1 4
20 1000 0 2 3 1000000000
0 1 2 0 1 0 1 2 0 1 0 1 2 0 1 0 1 2 0 1
30 2 1 0 1 1000000000
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 0 0
30 2 1 1 1 1000000000
1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
30 5 2 3 1 1000000000
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 0 0
0 0 0 0 0 0
"""

EXAMPLES = [
    SAMPLE,
    "2 1 0 0 0 0\n0 0\n0 0 0 0 0 0\n",
    "2 1000 999 999 999 1000000000\n999 999\n0 0 0 0 0 0\n",
    "50 1000 999 998 997 1000000000\n" + " ".join(str((i * 37) % 1000) for i in range(50)) + "\n0 0 0 0 0 0\n",
    "3 7 0 1 0 123456789\n1 2 3\n0 0 0 0 0 0\n",
    "50 2 1 1 1 999999999\n" + " ".join("1" if i % 3 == 0 else "0" for i in range(50)) + "\n0 0 0 0 0 0\n",
    "4 10 1 0 1 1\n9 0 0 9\n2 3 2 2 2 0\n1 2\n0 0 0 0 0 0\n",
]


@st.composite
def dataset(draw):
    n = draw(st.one_of(st.integers(2, 5), st.integers(2, 50), st.sampled_from([2, 50])))
    m = draw(st.one_of(st.integers(1, 10), st.integers(1, 1000), st.sampled_from([1, 2, 1000])))
    coef = st.one_of(st.integers(0, m - 1), st.sampled_from([0, m - 1]))
    a = draw(coef)
    b = draw(coef)
    c = draw(coef)
    t = draw(st.one_of(st.integers(0, 10), st.integers(0, 10**9), st.sampled_from([0, 1, 10**9])))
    s = draw(st.lists(st.integers(0, m - 1), min_size=n, max_size=n))
    return f"{n} {m} {a} {b} {c} {t}\n" + " ".join(map(str, s)) + "\n"


@st.composite
def _inputs(draw):
    ds = draw(st.lists(dataset(), min_size=1, max_size=4))
    return "".join(ds) + "0 0 0 0 0 0\n"


def inputs():
    return _inputs()

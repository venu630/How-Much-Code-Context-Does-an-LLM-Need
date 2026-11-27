# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 4\n0 3\n",
    "2 4\n0 5\n",
    "4 1000000000\n0 1000 1000000 1000000000\n",
    "1 1\n0\n",
    "9 10\n0 3 5 7 100 110 200 300 311\n",
    "1 1000000000\n0\n",
    "5 1\n0 1 2 3 4\n",
    "3 2\n0 2 4\n",
    "200 1000000000\n" + " ".join(str(i * 5000000) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    T = draw(st.one_of(st.integers(1, 10), st.integers(1, 1000), st.integers(1, 10**9)))
    gap_max = draw(st.sampled_from([1, 3, 10, 1000, 10**6, 10**9]))
    ts = [0]
    for _ in range(n - 1):
        g = draw(st.integers(1, gap_max))
        nt = ts[-1] + g
        if nt > 10**9:
            break
        ts.append(nt)
    return f"{len(ts)} {T}\n" + " ".join(map(str, ts)) + "\n"


def inputs():
    return _gen()

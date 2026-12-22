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
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=150))
    bound = draw(st.sampled_from([n, n * 2, 1000, 10**6, 10**9]))
    bound = max(bound, n - 1)
    bound = min(bound, 10**9)
    if n > 1:
        rest = draw(st.sets(st.integers(min_value=1, max_value=max(1, bound)),
                            min_size=n - 1, max_size=n - 1))
    else:
        rest = set()
    ts = [0] + sorted(rest)
    T = draw(st.one_of(st.integers(min_value=1, max_value=10),
                       st.integers(min_value=1, max_value=10**6),
                       st.integers(min_value=1, max_value=10**9)))
    return f"{n} {T}\n" + " ".join(map(str, ts)) + "\n"


def inputs():
    return _gen()

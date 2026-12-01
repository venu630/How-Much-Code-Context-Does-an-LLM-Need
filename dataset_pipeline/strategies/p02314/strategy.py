# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, ds):
    return f"{n} {len(ds)}\n" + " ".join(map(str, ds)) + "\n"


EXAMPLES = [
    "55 4\n1 5 10 50\n",
    "15 6\n1 2 7 8 12 50\n",
    "65 6\n1 2 7 8 12 50\n",
    "1 1\n1\n",
    "50000 1\n1\n",
    "50000 20\n1 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 9999 10000 5000\n",
    "1 3\n10000 1 9999\n",
    "49999 5\n1 3 4 10000 7777\n",
    "6 3\n1 3 4\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 50000), st.integers(1, 100),
                       st.sampled_from([1, 2, 50000, 49999, 10000, 9999])))
    m = draw(st.one_of(st.integers(1, 5), st.integers(1, 20)))
    small = draw(st.booleans())
    hi = draw(st.sampled_from([20, 100, 10000])) if small else 10000
    hi = max(hi, m)
    others = draw(st.lists(st.integers(2, max(2, hi)), min_size=m - 1,
                           max_size=m - 1, unique=True)) if m > 1 else []
    if len(others) < m - 1:
        others = list(range(2, m + 1))
    ds = [1] + others
    perm = draw(st.permutations(ds))
    return _fmt(n, list(perm))


def inputs():
    return _gen()

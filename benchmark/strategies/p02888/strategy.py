# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "4\n3 4 2 1\n",
    "3\n1 1000 1\n",
    "7\n218 786 704 233 645 728 389\n",
    "3\n5 5 5\n",
    "5\n2 2 3 3 3\n",
    "6\n1 1 1 2 2 2\n",
    "8\n4 4 4 4 7 7 7 7\n",
    "3\n1 1 1\n",
    "10\n1000 1000 1000 999 999 1 1 2 3 500\n",
    "200\n" + " ".join(str((i % 13) + 1) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    n = draw(st.integers(3, 200 if mode != 3 else 8))
    if mode == 0:
        hi = draw(st.integers(1, 10))
        vals = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    elif mode == 1:
        pool = draw(st.lists(st.integers(1, 1000), min_size=1, max_size=6))
        vals = draw(st.lists(st.sampled_from(pool), min_size=n, max_size=n))
    elif mode == 2:
        n = draw(st.integers(3, 80))
        vals = draw(st.lists(st.integers(1, 1000), min_size=n, max_size=n))
    else:
        vals = draw(st.lists(st.integers(1, 1000), min_size=n, max_size=n))
    return "%d\n%s\n" % (n, " ".join(map(str, vals)))


def inputs():
    return _gen()

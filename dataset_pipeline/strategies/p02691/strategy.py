# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "6\n2 3 3 1 3 1\n",
    "6\n5 2 4 2 8 8\n",
    "32\n3 1 4 1 5 9 2 6 5 3 5 8 9 7 9 3 2 3 8 4 6 2 6 4 3 3 8 3 2 7 9 5\n",
    "2\n1 1\n",
    "2\n1000000000 1000000000\n",
    "3\n1 1 1\n",
    "200\n" + " ".join(["1"] * 200) + "\n",
    "200\n" + " ".join(str((i % 7) + 1) for i in range(200)) + "\n",
    "5\n1000000000 1 1 1 1000000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        hi = draw(st.integers(min_value=1, max_value=5))
        vals = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    elif mode == 1:
        vals = draw(st.lists(st.integers(1, max(1, n)), min_size=n, max_size=n))
    elif mode == 2:
        vals = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    else:
        vals = draw(
            st.lists(
                st.one_of(st.integers(1, 3), st.integers(1, 10**9)),
                min_size=n,
                max_size=n,
            )
        )
    return f"{n}\n{' '.join(map(str, vals))}\n"


def inputs():
    return _gen()

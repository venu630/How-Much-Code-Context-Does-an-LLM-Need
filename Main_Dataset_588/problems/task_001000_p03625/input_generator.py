from hypothesis import strategies as st

EXAMPLES = [
    "6\n3 1 2 4 2 1\n",
    "4\n1 2 3 4\n",
    "10\n3 3 3 3 4 4 4 5 5 5\n",
    "4\n1 1 1 1\n",
    "4\n1000000000 1000000000 1000000000 1000000000\n",
    "5\n1000000000 1000000000 999999999 999999999 1\n",
    "4\n7 7 3 3\n",
    "8\n5 5 5 5 9 9 2 2\n",
    "6\n1 1 2 3 4 5\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=4, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        hi = draw(st.integers(min_value=1, max_value=10))
        vals = draw(st.lists(st.integers(min_value=1, max_value=hi), min_size=n, max_size=n))
    elif mode == 1:
        vals = draw(st.lists(st.integers(min_value=1, max_value=10**9), min_size=n, max_size=n))
    elif mode == 2:
        pool = draw(st.lists(st.integers(min_value=10**9 - 20, max_value=10**9), min_size=1, max_size=6))
        vals = draw(st.lists(st.sampled_from(pool), min_size=n, max_size=n))
    else:
        pool = draw(st.lists(st.integers(min_value=1, max_value=10**9), min_size=1, max_size=max(1, n // 2)))
        vals = draw(st.lists(st.sampled_from(pool), min_size=n, max_size=n))
    return f"{n}\n" + " ".join(map(str, vals)) + "\n"


def inputs():
    return _gen()

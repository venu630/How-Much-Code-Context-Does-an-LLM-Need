# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n2 1 2\n",
    "3\n2 2 2\n",
    "10\n3 1 4 1 5 9 2 6 5 3\n",
    "1\n1\n",
    "5\n1 1 1 1 1\n",
    "6\n1 2 3 4 5 6\n",
    "4\n4 4 4 4\n",
    "200\n" + " ".join(str((i % 200) + 1) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        a = draw(st.lists(st.integers(min_value=1, max_value=n), min_size=n, max_size=n))
    elif mode == 1:
        if n == 1:
            a = [1]
        else:
            a = draw(st.lists(st.integers(min_value=2, max_value=n), min_size=n, max_size=n))
    else:
        a = draw(st.lists(st.integers(min_value=1, max_value=n), min_size=n, max_size=n))
        pos = sorted(draw(st.sets(st.integers(min_value=0, max_value=n - 1), max_size=n)))
        for k, p in enumerate(pos):
            a[p] = k + 1
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()

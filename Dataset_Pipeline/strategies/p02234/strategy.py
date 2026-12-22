# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(dims):
    n = len(dims) - 1
    lines = [str(n)]
    for i in range(n):
        lines.append(f"{dims[i]} {dims[i+1]}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "6\n30 35\n35 15\n15 5\n5 10\n10 20\n20 25\n",
    "1\n1 1\n",
    "1\n100 100\n",
    "2\n1 100\n100 1\n",
    _fmt([100] * 101),
    _fmt([1] * 101),
    _fmt([(i % 100) + 1 for i in range(101)]),
    _fmt([100 if i % 2 == 0 else 1 for i in range(101)]),
    "3\n10 100\n100 5\n5 50\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 30), st.integers(1, 100)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        dims = draw(st.lists(st.integers(1, 100), min_size=n + 1, max_size=n + 1))
    elif mode == 1:
        dims = draw(st.lists(st.integers(1, 5), min_size=n + 1, max_size=n + 1))
    elif mode == 2:
        dims = draw(st.lists(st.sampled_from([1, 2, 50, 99, 100]), min_size=n + 1, max_size=n + 1))
    else:
        v = draw(st.integers(1, 100))
        dims = [v] * (n + 1)
    return _fmt(dims)


def inputs():
    return _gen()

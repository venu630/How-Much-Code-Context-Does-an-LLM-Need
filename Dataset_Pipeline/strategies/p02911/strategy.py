# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, k, a):
    return f"{n} {k} {len(a)}\n" + "".join(f"{x}\n" for x in a)


EXAMPLES = [
    "6 3 4\n3\n1\n3\n2\n",
    "6 5 4\n3\n1\n3\n2\n",
    "10 13 15\n3\n1\n4\n1\n5\n9\n2\n6\n5\n3\n5\n8\n9\n7\n9\n",
    "2 1 1\n1\n",
    "2 1000000000 1\n2\n",
    _fmt(5, 200, [1] * 200),
    _fmt(200, 199, list(range(1, 201))),
    _fmt(3, 2, [1, 2, 3, 1, 2]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 200))
    q = draw(st.integers(1, 200))
    a = draw(st.lists(st.integers(1, n), min_size=q, max_size=q))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        k = draw(st.integers(1, 10))
    elif mode == 1:
        k = draw(st.integers(max(1, q - 10), q + 10))
    else:
        k = draw(st.integers(1, 10**9))
    return _fmt(n, k, a)


def inputs():
    return _gen()

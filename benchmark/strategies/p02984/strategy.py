# MASK_UNREACHABLE
from hypothesis import strategies as st


def _build(xs):
    n = len(xs)
    a = [xs[i] + xs[(i + 1) % n] for i in range(n)]
    return f"{n}\n{' '.join(map(str, a))}\n"


EXAMPLES = [
    "3\n2 2 4\n",
    "5\n3 8 7 5 5\n",
    "3\n1000000000 1000000000 0\n",
    "3\n0 0 0\n",
    _build([500000000] * 3),
    _build([i * 1000 % 500000001 for i in range(199)]),
    _build([0, 500000000] * 99 + [0]),
    _build([(i * 7919) % 13 for i in range(101)]),
]


@st.composite
def _gen(draw):
    k = draw(st.integers(min_value=1, max_value=100))
    n = 2 * k + 1
    mode = draw(st.sampled_from(["small", "big", "mixed", "zero"]))
    if mode == "small":
        xs = draw(st.lists(st.integers(0, 10), min_size=n, max_size=n))
    elif mode == "big":
        xs = draw(st.lists(st.integers(400000000, 500000000), min_size=n, max_size=n))
    elif mode == "zero":
        xs = draw(st.lists(st.sampled_from([0, 500000000]), min_size=n, max_size=n))
    else:
        xs = draw(st.lists(st.integers(0, 500000000), min_size=n, max_size=n))
    return _build(xs)


def inputs():
    return _gen()

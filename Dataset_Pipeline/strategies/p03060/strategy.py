# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(v, c):
    return "%d\n%s\n%s\n" % (
        len(v),
        " ".join(map(str, v)),
        " ".join(map(str, c)),
    )


EXAMPLES = [
    # Sample 1
    "3\n10 2 5\n6 3 4\n",
    # Sample 2
    "4\n13 21 6 19\n11 30 6 15\n",
    # Sample 3: every gem costs more than it is worth
    "1\n1\n50\n",
    # Single gem, maximum profit
    "1\n50\n1\n",
    # Maximum N, every gem worth 50 and costing 1
    _fmt([50] * 20, [1] * 20),
    # Maximum N, every gem has value equal to cost
    _fmt([25] * 20, [25] * 20),
    # Maximum N, values and costs in opposite orders
    _fmt(list(range(1, 21)), list(range(20, 0, -1))),
    # Mix of profitable, break-even and losing gems
    "5\n1 50 30 30 10\n50 1 30 29 11\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=20))
    mode = draw(st.sampled_from(["any", "small", "extreme"]))

    if mode == "any":
        val = st.integers(min_value=1, max_value=50)
    elif mode == "small":
        val = st.integers(min_value=1, max_value=5)
    else:
        val = st.sampled_from([1, 2, 25, 49, 50])

    v = draw(st.lists(val, min_size=n, max_size=n))
    c = draw(st.lists(val, min_size=n, max_size=n))
    return _fmt(v, c)


def inputs():
    return _gen()

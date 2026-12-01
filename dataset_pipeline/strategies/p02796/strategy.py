# MASK_UNREACHABLE
from hypothesis import strategies as st


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["small", "medium", "large"]))
    if mode == "small":
        xmax = max(n - 1, draw(st.integers(min_value=0, max_value=50)))
        lmax = draw(st.integers(min_value=1, max_value=10))
    elif mode == "medium":
        xmax = max(n - 1, draw(st.integers(min_value=0, max_value=10000)))
        lmax = draw(st.integers(min_value=1, max_value=1000))
    else:
        xmax = 10**9
        lmax = 10**9
    xs = draw(st.lists(st.integers(min_value=0, max_value=xmax),
                       min_size=n, max_size=n, unique=True))
    ls = draw(st.lists(st.integers(min_value=1, max_value=lmax),
                       min_size=n, max_size=n))
    lines = [str(n)] + ["%d %d" % (a, b) for a, b in zip(xs, ls)]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()


EXAMPLES = [
    "4\n2 4\n4 3\n9 3\n100 5\n",
    "2\n8 20\n1 10\n",
    "5\n10 1\n2 1\n4 1\n6 1\n8 1\n",
    "1\n0 1\n",
    "1\n1000000000 1000000000\n",
    "3\n0 1000000000\n1000000000 1000000000\n500000000 1\n",
    "4\n0 2\n4 2\n8 2\n2 1\n",
    "6\n1 1\n2 1\n3 1\n4 1\n5 1\n6 1\n",
]

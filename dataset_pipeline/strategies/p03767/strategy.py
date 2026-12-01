# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2\n5 2 8 5 1 5\n",
    "10\n" + " ".join(["1000000000"] * 30) + "\n",
    "1\n1 1 1\n",
    "1\n1 2 3\n",
    "1\n1000000000 1 500000000\n",
    "3\n9 8 7 6 5 4 3 2 1\n",
    "66\n" + " ".join(str(i + 1) for i in range(198)) + "\n",
    "66\n" + " ".join(str(1000000000 - i * 7) for i in range(198)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=66))
    mode = draw(st.sampled_from(["small", "full", "dup", "sorted"]))
    if mode == "small":
        vals = draw(st.lists(st.integers(1, 10), min_size=3 * n, max_size=3 * n))
    elif mode == "full":
        vals = draw(st.lists(st.integers(1, 10**9), min_size=3 * n, max_size=3 * n))
    elif mode == "dup":
        pool = draw(st.lists(st.integers(1, 10**9), min_size=1, max_size=3))
        vals = draw(st.lists(st.sampled_from(pool), min_size=3 * n, max_size=3 * n))
    else:
        vals = sorted(draw(st.lists(st.integers(1, 10**9), min_size=3 * n, max_size=3 * n)))
        if draw(st.booleans()):
            vals.reverse()
    return f"{n}\n" + " ".join(map(str, vals)) + "\n"


def inputs():
    return _gen()

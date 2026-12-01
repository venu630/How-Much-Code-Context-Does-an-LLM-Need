# MASK_UNREACHABLE
from hypothesis import strategies as st


EXAMPLES = [
    "5 3\n1 2 2 4 5\n",
    "4 1\n6 6 6 6\n",
    "10 4\n17 13 13 12 15 20 10 13 17 11\n",
    "1 1\n1\n",
    "1 1\n1000\n",
    "3 3\n1000 1 1000\n",
    "6 2\n1 1 1 1 1 1\n",
    "200 200\n" + " ".join(["1000"] * 200) + "\n",
    "200 7\n" + " ".join(str((i * 37) % 1000 + 1) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    k = draw(st.integers(min_value=1, max_value=n))
    mode = draw(st.sampled_from(["any", "small", "const", "big"]))
    if mode == "any":
        p = draw(st.lists(st.integers(1, 1000), min_size=n, max_size=n))
    elif mode == "small":
        p = draw(st.lists(st.integers(1, 5), min_size=n, max_size=n))
    elif mode == "const":
        v = draw(st.integers(1, 1000))
        p = [v] * n
    else:
        p = draw(st.lists(st.integers(990, 1000), min_size=n, max_size=n))
    return f"{n} {k}\n" + " ".join(map(str, p)) + "\n"


def inputs():
    return _gen()

# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "4\n6 5 6 8\n",
    "5\n4 5 3 5 4\n",
    "5\n9 5 6 8 4\n",
    "1\n1\n",
    "1\n100\n",
    "20\n" + " ".join(str(i) for i in range(1, 21)) + "\n",
    "20\n" + " ".join(str(100 - i) for i in range(20)) + "\n",
    "20\n" + " ".join(["7"] * 20) + "\n",
    "3\n100 1 100\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 20))
    mode = draw(st.sampled_from(["any", "small", "sorted", "desc"]))
    if mode == "small":
        h = draw(st.lists(st.integers(1, 3), min_size=n, max_size=n))
    else:
        h = draw(st.lists(st.integers(1, 100), min_size=n, max_size=n))
        if mode == "sorted":
            h.sort()
        elif mode == "desc":
            h.sort(reverse=True)
    return f"{n}\n{' '.join(map(str, h))}\n"


def inputs():
    return _gen()

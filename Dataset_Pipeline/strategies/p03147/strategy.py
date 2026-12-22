# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4\n1 2 2 1\n",
    "5\n3 1 2 3 1\n",
    "8\n4 23 75 0 23 96 50 100\n",
    "1\n0\n",
    "1\n100\n",
    "3\n0 0 0\n",
    "100\n" + " ".join("100" if i % 2 == 0 else "0" for i in range(100)) + "\n",
    "100\n" + " ".join(str(i) for i in range(100)) + "\n",
    "100\n" + " ".join(["100"] * 100) + "\n",
    "6\n5 5 0 5 5 0\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    mode = draw(st.integers(min_value=0, max_value=4))
    if mode == 0:
        h = draw(st.lists(st.integers(0, 100), min_size=n, max_size=n))
    elif mode == 1:
        h = draw(st.lists(st.integers(0, 3), min_size=n, max_size=n))
    elif mode == 2:
        h = draw(st.lists(st.sampled_from([0, 100]), min_size=n, max_size=n))
    elif mode == 3:
        h = sorted(draw(st.lists(st.integers(0, 100), min_size=n, max_size=n)))
        if draw(st.booleans()):
            h = h[::-1]
    else:
        v = draw(st.integers(0, 100))
        h = [v] * n
    return f"{n}\n{' '.join(map(str, h))}\n"


def inputs():
    return _gen()

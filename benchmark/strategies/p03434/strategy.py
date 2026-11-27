# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2\n3 1\n",
    "3\n2 7 4\n",
    "4\n20 18 2 18\n",
    "1\n1\n",
    "1\n100\n",
    "100\n" + " ".join(["100"] * 100) + "\n",
    "100\n" + " ".join(str(i) for i in range(1, 101)) + "\n",
    "5\n5 5 5 5 5\n",
    "99\n" + " ".join(str((i * 37) % 100 + 1) for i in range(99)) + "\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 2))
    if mode == 0:
        n = draw(st.integers(1, 5))
    else:
        n = draw(st.integers(1, 100))
    if mode == 2:
        pool = draw(st.lists(st.integers(1, 100), min_size=1, max_size=3))
        a = draw(st.lists(st.sampled_from(pool), min_size=n, max_size=n))
    else:
        a = draw(st.lists(st.integers(1, 100), min_size=n, max_size=n))
    return f"{n}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()

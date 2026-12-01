# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n1 2 3\n",
    "4\n1 3 1 1\n",
    "8\n27 23 76 2 3 5 62 52\n",
    "2\n1 1\n",
    "2\n1 100\n",
    "100\n" + " ".join(["100"] * 100) + "\n",
    "100\n" + " ".join(["1"] * 100) + "\n",
    "5\n1 1 1 1 100\n",
    "7\n" + " ".join(str((i * 37) % 100 + 1) for i in range(7)) + "\n",
    "99\n" + " ".join(str(1 if i % 2 else 100) for i in range(99)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=100))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        ws = draw(st.lists(st.integers(1, 100), min_size=n, max_size=n))
    elif mode == 1:
        ws = draw(st.lists(st.integers(1, 5), min_size=n, max_size=n))
    else:
        v = draw(st.integers(1, 100))
        ws = [v] * n
    return f"{n}\n{' '.join(map(str, ws))}\n"


def inputs():
    return _gen()

# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2\n3 4\n",
    "3\n500 300 200\n",
    "5\n138 138 138 138 138\n",
    "2\n1 1\n",
    "2\n1000 1000\n",
    "50\n" + " ".join(["1000"] * 50) + "\n",
    "50\n" + " ".join(str(i * 20) for i in range(1, 51)) + "\n",
    "50\n" + " ".join(str(1000 - i) for i in range(50)) + "\n",
    "4\n1 1000 1 1000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=50))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        vals = draw(st.lists(st.integers(1, 1000), min_size=n, max_size=n))
    elif mode == 1:
        vals = draw(st.lists(st.sampled_from([1, 2, 999, 1000, 500]), min_size=n, max_size=n))
    else:
        x = draw(st.integers(1, 1000))
        vals = [x] * n
    return f"{n}\n{' '.join(map(str, vals))}\n"


def inputs():
    return _gen()

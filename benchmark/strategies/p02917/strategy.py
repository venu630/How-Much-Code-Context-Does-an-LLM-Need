# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "3\n2 5\n",
    "2\n3\n",
    "6\n0 153 10 10 23\n",
    "2\n0\n",
    "2\n100000\n",
    "100\n" + " ".join(["100000"] * 99) + "\n",
    "100\n" + " ".join(str((i * 7919) % 100001) for i in range(99)) + "\n",
    "5\n0 0 0 0\n",
    "4\n100000 0 100000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=100))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        v = st.integers(0, 100000)
    elif mode == 1:
        v = st.integers(0, 10)
    elif mode == 2:
        v = st.sampled_from([0, 1, 99999, 100000])
    else:
        c = draw(st.integers(0, 100000))
        v = st.just(c)
    b = draw(st.lists(v, min_size=n - 1, max_size=n - 1))
    return f"{n}\n" + " ".join(map(str, b)) + "\n"


def inputs():
    return _gen()

# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "000\n",
    "10010010\n",
    "0\n",
    "1\n",
    "01\n",
    "11\n",
    "0101010101\n",
    "1" * 200 + "\n",
    "01" * 100 + "\n",
    "0011" * 50 + "\n",
]


@st.composite
def _gen(draw):
    kind = draw(st.integers(0, 4))
    n = draw(st.integers(1, 200))
    if kind == 0:
        s = "".join(draw(st.lists(st.sampled_from("01"), min_size=n, max_size=n)))
    elif kind == 1:
        s = draw(st.sampled_from("01")) * n
    elif kind == 2:
        start = draw(st.integers(0, 1))
        s = "".join(str((start + i) % 2) for i in range(n))
    elif kind == 3:
        # alternating pattern with a few flips
        start = draw(st.integers(0, 1))
        chars = [str((start + i) % 2) for i in range(n)]
        flips = draw(st.lists(st.integers(0, n - 1), max_size=5))
        for f in flips:
            chars[f] = "1" if chars[f] == "0" else "0"
        s = "".join(chars)
    else:
        s = "".join(draw(st.lists(st.sampled_from("01"), min_size=1, max_size=5)))
    return s + "\n"


def inputs():
    return _gen()

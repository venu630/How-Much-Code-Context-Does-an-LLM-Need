# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4\n0224\n",
    "6\n123123\n",
    "19\n3141592653589793238\n",
    "4\n0000\n",
    "4\n9999\n",
    "10\n0123456789\n",
    "200\n" + ("0123456789" * 20) + "\n",
    "200\n" + ("7" * 200) + "\n",
    "30\n" + ("98" * 15) + "\n",
    "150\n" + ("".join(str((i * 7 + 3) % 10) for i in range(150))) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=4, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        alphabet = "0123456789"
    elif mode == 1:
        k = draw(st.integers(min_value=1, max_value=3))
        alphabet = "".join(draw(st.lists(st.sampled_from("0123456789"), min_size=k, max_size=k, unique=True)))
    elif mode == 2:
        alphabet = "01"
    else:
        alphabet = "0123456789"
    s = draw(st.text(alphabet=alphabet, min_size=n, max_size=n))
    return f"{n}\n{s}\n"


def inputs():
    return _gen()

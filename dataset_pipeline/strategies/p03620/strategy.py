# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "1010\n1100\n",
    "1\n0\n",
    "11010\n10001\n",
    "0100100\n1111111\n",
    "0\n0\n",
    "1\n1\n",
    "000\n000\n",
    "101\n000\n",
    "0110\n0110\n",
    "1" * 200 + "\n" + "0" * 199 + "1" + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 30), st.integers(1, 200)))
    bit = st.sampled_from("01")
    mode = draw(st.integers(0, 5))
    if mode == 0:
        # B all zeros
        b = "0" * n
        a = draw(st.one_of(st.just("0" * n), st.text(alphabet="01", min_size=n, max_size=n)))
    elif mode == 1:
        # A equals B
        b = draw(st.text(alphabet="01", min_size=n, max_size=n))
        a = b
    elif mode == 2:
        # sparse B
        k = draw(st.integers(1, min(3, n)))
        pos = draw(st.lists(st.integers(0, n - 1), min_size=1, max_size=k, unique=True))
        bl = ["0"] * n
        for p in pos:
            bl[p] = "1"
        b = "".join(bl)
        a = draw(st.text(alphabet="01", min_size=n, max_size=n))
    else:
        a = "".join(draw(st.lists(bit, min_size=n, max_size=n)))
        b = "".join(draw(st.lists(bit, min_size=n, max_size=n)))
    return a + "\n" + b + "\n"


def inputs():
    return _gen()

# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "10\n",
    "1\n",
    "11\n",
    "100\n",
    "1111111111\n",
    "1000000000000000000000000000000000000000\n",
    "1001110110011010101010101010101011101011\n",
    "1" * 200 + "\n",
    "1" + "0" * 199 + "\n",
    "1010101010101010101010101010101010101010101010101\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["random", "ones", "zeros", "sparse", "dense"]))
    if mode == "ones":
        rest = "1" * (n - 1)
    elif mode == "zeros":
        rest = "0" * (n - 1)
    else:
        if mode == "sparse":
            alph = st.sampled_from("0000001")
        elif mode == "dense":
            alph = st.sampled_from("1111110")
        else:
            alph = st.sampled_from("01")
        rest = "".join(draw(st.lists(alph, min_size=n - 1, max_size=n - 1)))
    return "1" + rest + "\n"


def inputs():
    return _gen()

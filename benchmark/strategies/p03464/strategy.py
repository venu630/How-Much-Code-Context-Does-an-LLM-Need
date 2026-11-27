# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4\n3 4 3 2\n",
    "5\n3 4 100 3 2\n",
    "10\n2 2 2 2 2 2 2 2 2 2\n",
    "1\n2\n",
    "1\n3\n",
    "1\n1000000000\n",
    "3\n1000000000 1000000000 2\n",
    "6\n2 3 5 7 11 2\n",
    "200\n" + " ".join(["1000000000"] * 199 + ["2"]) + "\n",
    "5\n7 7 7 7 7\n",
]


@st.composite
def _gen(draw):
    k = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["small", "mixed", "large", "tiny"]))
    if mode == "tiny":
        val = st.integers(min_value=2, max_value=4)
    elif mode == "small":
        val = st.integers(min_value=2, max_value=20)
    elif mode == "large":
        val = st.integers(min_value=2, max_value=10**9)
    else:
        val = st.one_of(
            st.integers(min_value=2, max_value=10),
            st.integers(min_value=2, max_value=10**9),
            st.just(10**9),
        )
    a = draw(st.lists(val, min_size=k, max_size=k))
    if draw(st.booleans()):
        a[-1] = 2
    return f"{k}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()

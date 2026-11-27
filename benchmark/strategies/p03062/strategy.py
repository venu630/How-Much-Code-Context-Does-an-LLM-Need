# MASK_UNREACHABLE
import hypothesis.strategies as st

LIM = 10**9

EXAMPLES = [
    "3\n-10 5 -4\n",
    "5\n10 -4 -8 -11 3\n",
    "11\n-1000000000 1000000000 -1000000000 1000000000 -1000000000 0 1000000000 -1000000000 1000000000 -1000000000 1000000000\n",
    "2\n0 0\n",
    "2\n-1 -1\n",
    "2\n-1000000000 1000000000\n",
    "3\n-1000000000 -1000000000 -1000000000\n",
    "4\n-5 0 3 -2\n",
    "200\n" + " ".join(str(-LIM if i % 2 == 0 else LIM) for i in range(199)) + " -1000000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.sampled_from(["small", "big", "extreme", "mixed"]))
    if mode == "small":
        elem = st.integers(min_value=-10, max_value=10)
    elif mode == "big":
        elem = st.integers(min_value=-LIM, max_value=LIM)
    elif mode == "extreme":
        elem = st.sampled_from([-LIM, LIM, 0, -1, 1, -LIM + 1, LIM - 1])
    else:
        elem = st.one_of(
            st.integers(min_value=-LIM, max_value=LIM),
            st.integers(min_value=-3, max_value=3),
            st.sampled_from([-LIM, LIM]),
        )
    a = draw(st.lists(elem, min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()

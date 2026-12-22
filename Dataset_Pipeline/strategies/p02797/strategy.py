# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "4 2 3\n",
    "5 3 100\n",
    "1 0 2\n",
    "1 1 5\n",
    "200 200 999999999\n",
    "200 0 2\n",
    "200 199 3\n",
    "10 0 1000000000\n",
    "10 4 1000000000\n",
    "7 3 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 200)))
    k = draw(st.one_of(
        st.just(0),
        st.just(n),
        st.just(max(0, n - 1)),
        st.integers(0, n),
    ))
    s = draw(st.one_of(
        st.integers(2, 10**9 - 1),
        st.integers(2, 10),
        st.integers(2, 10**9 - 1),
        st.sampled_from([2, 3, 10**9 - 1, 1, 10**9]),
    ))
    return f"{n} {k} {s}\n"


def inputs():
    return _gen()

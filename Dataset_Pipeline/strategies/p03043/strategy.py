# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "3 10\n",
    "100000 5\n",
    "1 1\n",
    "1 100000\n",
    "100000 100000\n",
    "100000 1\n",
    "5 5\n",
    "2 3\n",
    "7 64\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=100000),
        st.sampled_from([1, 2, 99999, 100000]),
    ))
    k = draw(st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=100000),
        st.sampled_from([1, 2, 1024, 65536, 99999, 100000]),
        st.just(n),
    ))
    k = max(1, min(100000, k))
    return f"{n} {k}\n"


def inputs():
    return _gen()

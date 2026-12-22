# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 3\n7 9\n",
    "3 0\n3 4 5\n",
    "10 10\n158260522 877914575 602436426 24979445 861648772 623690081 433933447 476190629 262703497 211047202\n",
    "1 0\n1\n",
    "1 1000000000\n1000000000\n",
    "1 1000000000\n1\n",
    "5 0\n1000000000 1000000000 1000000000 1000000000 1000000000\n",
    "4 7\n1 1 1 1\n",
    "3 999999999\n1000000000 1 500000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    k = draw(st.one_of(
        st.integers(min_value=0, max_value=10),
        st.integers(min_value=0, max_value=1000),
        st.integers(min_value=0, max_value=10**9),
        st.sampled_from([0, 1, 10**9, 10**9 - 1]),
    ))
    val = st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=10**9),
        st.sampled_from([1, 10**9]),
    )
    a = draw(st.lists(val, min_size=n, max_size=n))
    return f"{n} {k}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()

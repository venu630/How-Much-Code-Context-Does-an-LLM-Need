# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n5 2 4\n",
    "4\n631 577 243 199\n",
    "10\n2184 2126 1721 1800 1024 2528 3360 1945 1280 1776\n",
    "1\n1\n",
    "1\n1000000000\n",
    "1\n536870912\n",
    "5\n999999999 999999999 999999999 999999999 999999999\n",
    "200\n" + " ".join(str(536870912 if i % 2 == 0 else 1000000000) for i in range(200)) + "\n",
]


def _val():
    return st.one_of(
        st.integers(min_value=1, max_value=10**9),
        st.integers(min_value=0, max_value=29).map(lambda e: 1 << e),
        st.tuples(st.integers(min_value=0, max_value=29), st.integers(min_value=1, max_value=10**9)).map(
            lambda t: max(1, min(10**9, (t[1] >> t[0]) << t[0]))
        ),
        st.integers(min_value=0, max_value=5 * 10**8 - 1).map(lambda x: 2 * x + 1),
        st.sampled_from([1, 2, 10**9, 999999999, 536870912]),
    )


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    a = draw(st.lists(_val(), min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()

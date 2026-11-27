# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 3 5\n1\n2\n3\n6\n12\n",
    "6 3 3\n7\n6\n2\n8\n10\n6\n",
    "2 1 1\n1\n1\n",
    "2 1000000000 1000000000\n1\n1000000000\n",
    "3 2 1\n5\n5\n5\n",
    "4 1 1\n1\n2\n3\n4\n",
    "200 7 3\n" + "".join(f"{(i * 37) % 50 + 1}\n" for i in range(200)),
    "10 3 1000000000\n" + "".join(f"{1000000000 - i}\n" for i in range(10)),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    c = draw(st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=10**9),
    ))
    k = draw(st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=10**9),
    ))
    hi = draw(st.sampled_from([1, 5, 20, 100, 1000, 10**9]))
    ts = draw(st.lists(st.integers(min_value=1, max_value=hi), min_size=n, max_size=n))
    return f"{n} {c} {k}\n" + "".join(f"{t}\n" for t in ts)


def inputs():
    return _gen()

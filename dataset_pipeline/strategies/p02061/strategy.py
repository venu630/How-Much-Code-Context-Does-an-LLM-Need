# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n43\n9\n24\n",
    "1\n2\n",
    "1\n100000\n",
    "4\n11\n12\n13\n16\n",
    "5\n2\n3\n4\n5\n6\n",
    "3\n100000\n99999\n2\n",
    "6\n24\n24\n24\n18\n20\n17\n",
    "200\n" + "".join(f"{2 + i * 500}\n" for i in range(200)),
]


@st.composite
def _gen(draw):
    q = draw(st.integers(min_value=1, max_value=200))
    val = st.one_of(
        st.integers(min_value=2, max_value=100000),
        st.integers(min_value=2, max_value=100),
        st.integers(min_value=10, max_value=20),
        st.integers(min_value=99900, max_value=100000),
    )
    ns = draw(st.lists(val, min_size=q, max_size=q))
    return str(q) + "\n" + "".join(f"{n}\n" for n in ns)


def inputs():
    return _gen()

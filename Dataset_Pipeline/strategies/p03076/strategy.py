# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "29\n20\n7\n35\n120\n",
    "101\n86\n119\n108\n57\n",
    "123\n123\n123\n123\n123\n",
    "1\n1\n1\n1\n1\n",
    "10\n20\n30\n40\n50\n",
    "11\n11\n11\n11\n11\n",
    "10\n11\n12\n100\n9\n",
    "120\n110\n100\n1\n123\n",
]


@st.composite
def _gen(draw):
    val = st.one_of(
        st.integers(min_value=1, max_value=123),
        st.sampled_from([1, 9, 10, 11, 19, 20, 21, 99, 100, 101, 110, 119, 120, 121, 123]),
        st.integers(min_value=1, max_value=12).map(lambda k: k * 10),
    )
    vals = [draw(val) for _ in range(5)]
    return "\n".join(map(str, vals)) + "\n"


def inputs():
    return _gen()

# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n4\n2\n",
    "4\n4\n4\n",
    "1\n1\n2\n",
    "100\n100\n100\n",
    "1\n100\n2\n",
    "100\n1\n100\n",
    "50\n51\n50\n",
    "99\n2\n98\n",
]


@st.composite
def _gen(draw):
    a = draw(st.one_of(st.sampled_from([1, 100]), st.integers(1, 100)))
    b = draw(st.one_of(st.sampled_from([1, 100]), st.integers(1, 100)))
    h = 2 * draw(st.one_of(st.sampled_from([1, 50]), st.integers(1, 50)))
    return f"{a}\n{b}\n{h}\n"


def inputs():
    return _gen()

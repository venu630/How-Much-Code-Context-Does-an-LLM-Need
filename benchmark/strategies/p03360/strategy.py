# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 3 11\n1\n",
    "3 3 4\n2\n",
    "1 1 1\n1\n",
    "50 50 50\n10\n",
    "50 1 1\n10\n",
    "1 50 1\n5\n",
    "2 7 7\n3\n",
    "49 50 48\n1\n",
]


@st.composite
def _gen(draw):
    v = st.one_of(st.integers(1, 50), st.sampled_from([1, 50]))
    a = draw(v)
    b = draw(v)
    c = draw(v)
    k = draw(st.one_of(st.integers(1, 10), st.sampled_from([1, 10])))
    return f"{a} {b} {c}\n{k}\n"


def inputs():
    return _gen()

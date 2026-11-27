# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 1\nABC\n",
    "4 3\nCABA\n",
    "1 1\nA\n",
    "1 1\nC\n",
    "50 50\n" + "ABC" * 16 + "AB" + "\n",
    "50 1\n" + "C" * 50 + "\n",
    "50 25\n" + "B" * 50 + "\n",
    "2 2\nBA\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=50))
    k = draw(st.integers(min_value=1, max_value=n))
    s = draw(st.text(alphabet="ABC", min_size=n, max_size=n))
    return f"{n} {k}\n{s}\n"


def inputs():
    return _gen()

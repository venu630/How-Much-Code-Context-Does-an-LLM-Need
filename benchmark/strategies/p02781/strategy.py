# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "100\n1\n",
    "25\n2\n",
    "314159\n2\n",
    "9" * 100 + "\n3\n",
    "1\n1\n",
    "1\n3\n",
    "1" + "0" * 99 + "\n2\n",
    "9\n2\n",
    "5" + "0" * 50 + "3" + "0" * 20 + "\n3\n",
    "1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000007\n2\n",
]


@st.composite
def _number(draw):
    kind = draw(st.integers(0, 3))
    length = draw(st.integers(1, 100))
    if kind == 0:
        first = draw(st.sampled_from("123456789"))
        rest = draw(st.lists(st.sampled_from("0000000123456789"), min_size=length - 1, max_size=length - 1))
        return first + "".join(rest)
    if kind == 1:
        return "1" + "0" * (length - 1)
    if kind == 2:
        return "9" * length
    d = draw(st.sampled_from("123456789"))
    return d * length


@st.composite
def _input(draw):
    n = draw(_number())
    k = draw(st.integers(1, 3))
    return f"{n}\n{k}\n"


def inputs():
    return _input()

# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "30\n4\n",
    "1000000009\n1\n",
    "98765432109876543210\n58\n",
    "1\n1\n",
    "1\n100\n",
    "9\n9\n",
    "9" * 80 + "\n100\n",
    "1" + "0" * 79 + "\n37\n",
    "123456789\n2\n",
]


@st.composite
def _gen(draw):
    length = draw(st.integers(min_value=1, max_value=80))
    style = draw(st.integers(min_value=0, max_value=3))
    first = draw(st.sampled_from("123456789"))
    if style == 0:
        rest = "".join(draw(st.lists(st.sampled_from("0123456789"),
                                     min_size=length - 1, max_size=length - 1)))
    elif style == 1:
        first = "9"
        rest = "9" * (length - 1)
    elif style == 2:
        first = "1"
        rest = "0" * (length - 1)
    else:
        rest = "".join(draw(st.lists(st.sampled_from("09"),
                                     min_size=length - 1, max_size=length - 1)))
    k = first + rest
    d = draw(st.one_of(st.integers(min_value=1, max_value=10),
                       st.integers(min_value=1, max_value=100),
                       st.sampled_from([1, 2, 9, 99, 100])))
    return f"{k}\n{d}\n"


def inputs():
    return _gen()

# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4\n1231\n",
    "10\n2311312312\n",
    "2\n13\n",
    "2\n22\n",
    "3\n313\n",
    "5\n11111\n",
    "6\n333331\n",
    "7\n1313131\n",
    "200\n" + ("123" * 67)[:200] + "\n",
    "199\n" + ("2" * 199) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(min_value=2, max_value=10),
                       st.integers(min_value=2, max_value=200)))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        digits = draw(st.lists(st.sampled_from("123"), min_size=n, max_size=n))
    elif mode == 1:
        digits = draw(st.lists(st.sampled_from("13"), min_size=n, max_size=n))
    elif mode == 2:
        digits = draw(st.lists(st.sampled_from("12"), min_size=n, max_size=n))
    else:
        digits = draw(st.lists(st.sampled_from("23"), min_size=n, max_size=n))
    return f"{n}\n{''.join(digits)}\n"


def inputs():
    return _gen()

# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 4\n269-6650\n",
    "1 1\n---\n",
    "1 2\n7444\n",
    "1 1\n0-9\n",
    "5 5\n12345-67890\n",
    "5 5\n1234-567890\n",
    "2 3\n00-000\n",
    "5 1\n-----0-\n",
    "4 2\n9999999\n",
]

DIG = "0123456789"


@st.composite
def _gen(draw):
    a = draw(st.integers(1, 5))
    b = draw(st.integers(1, 5))
    n = a + b + 1
    mode = draw(st.integers(0, 2))
    if mode == 0:
        s = "".join(draw(st.lists(st.sampled_from(DIG), min_size=a, max_size=a)))
        s += "-"
        s += "".join(draw(st.lists(st.sampled_from(DIG), min_size=b, max_size=b)))
    elif mode == 1:
        chars = draw(st.lists(st.sampled_from(DIG + "-"), min_size=n, max_size=n))
        s = "".join(chars)
    else:
        chars = list(draw(st.lists(st.sampled_from(DIG), min_size=n, max_size=n)))
        chars[a] = "-"
        pos = draw(st.integers(0, n - 1))
        chars[pos] = draw(st.sampled_from(DIG + "-"))
        s = "".join(chars)
    return f"{a} {b}\n{s}\n"


def inputs():
    return _gen()

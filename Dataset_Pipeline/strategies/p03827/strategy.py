# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5\nIIDID\n",
    "7\nDDIDDII\n",
    "1\nI\n",
    "1\nD\n",
    "100\n" + "I" * 100 + "\n",
    "100\n" + "D" * 100 + "\n",
    "100\n" + "ID" * 50 + "\n",
    "100\n" + "D" * 50 + "I" * 50 + "\n",
    "3\nDII\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        s = draw(st.text(alphabet="ID", min_size=n, max_size=n))
    elif mode == 1:
        c = draw(st.sampled_from("ID"))
        s = c * n
    elif mode == 2:
        k = draw(st.integers(min_value=0, max_value=n))
        a, b = draw(st.sampled_from([("I", "D"), ("D", "I")]))
        s = a * k + b * (n - k)
    else:
        s = "".join(draw(st.lists(st.sampled_from("IID"), min_size=n, max_size=n)))
    return f"{n}\n{s}\n"


def inputs():
    return _gen()

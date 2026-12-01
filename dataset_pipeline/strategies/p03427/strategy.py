# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "100\n",
    "9995\n",
    "3141592653589793\n",
    "10\n",
    "99\n",
    "10000000000000000\n",
    "9999999999999999\n",
    "1999999999999999\n",
    "19\n",
    "8999\n",
]


@st.composite
def _structured(draw):
    length = draw(st.integers(2, 16))
    first = draw(st.integers(1, 9))
    kind = draw(st.integers(0, 2))
    if kind == 0:
        rest = "9" * (length - 1)
    elif kind == 1:
        k = draw(st.integers(0, length - 2))
        mid = draw(st.integers(0, 8))
        rest = "".join(
            str(draw(st.integers(0, 9))) for _ in range(length - 2 - k)
        ) + str(mid) + "9" * k
        rest = rest[-(length - 1):]
    else:
        rest = "".join(str(draw(st.integers(0, 9))) for _ in range(length - 1))
    return str(first) + rest + "\n"


def inputs():
    return st.one_of(
        _structured(),
        st.integers(10, 10**16).map(lambda x: f"{x}\n"),
        st.integers(10, 200).map(lambda x: f"{x}\n"),
    )

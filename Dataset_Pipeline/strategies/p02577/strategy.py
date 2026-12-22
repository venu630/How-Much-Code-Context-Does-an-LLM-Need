# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "123456789\n",
    "0\n",
    "31415926535897932384626433832795028841971693993751058209749445923078164062862089986280\n",
    "9\n",
    "1\n",
    "9" * 4000 + "\n",
    "1" + "0" * 3999 + "\n",
    "18\n",
    "8" * 200 + "\n",
]


@st.composite
def _num(draw):
    kind = draw(st.integers(0, 4))
    if kind == 0:
        return str(draw(st.integers(0, 1000)))
    if kind == 1:
        return str(9 * draw(st.integers(0, 10**18)))
    length = draw(st.integers(1, 4000 if kind == 2 else 300))
    first = draw(st.sampled_from("123456789"))
    rest = draw(st.text(alphabet="0123456789", min_size=length - 1, max_size=length - 1))
    s = first + rest
    if kind == 4:
        # adjust to make multiple of 9 by appending a digit
        r = sum(int(c) for c in s) % 9
        s = s + str((9 - r) % 9)
    return s


def inputs():
    return _num().map(lambda s: s + "\n")

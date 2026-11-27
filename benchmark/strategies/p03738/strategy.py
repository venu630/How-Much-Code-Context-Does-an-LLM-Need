# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = "1" + "0" * 100


@st.composite
def _num(draw):
    choice = draw(st.integers(0, 9))
    if choice == 0:
        return MAXV
    length = draw(st.integers(1, 100))
    first = draw(st.sampled_from("123456789"))
    rest = draw(st.text(alphabet="0123456789", min_size=length - 1, max_size=length - 1))
    return first + rest


@st.composite
def _inputs(draw):
    mode = draw(st.integers(0, 3))
    a = draw(_num())
    if mode == 0:
        b = draw(_num())
    elif mode == 1:
        b = a
    else:
        # same length, differ in one digit
        if a == MAXV:
            b = draw(_num())
        else:
            pos = draw(st.integers(0, len(a) - 1))
            digits = "123456789" if pos == 0 else "0123456789"
            d = draw(st.sampled_from(digits))
            b = a[:pos] + d + a[pos + 1:]
    return a + "\n" + b + "\n"


def inputs():
    return _inputs()


EXAMPLES = [
    "36\n24\n",
    "850\n3777\n",
    "9720246\n22516266\n",
    "123456789012345678901234567890\n234567890123456789012345678901\n",
    "1\n1\n",
    MAXV + "\n" + MAXV + "\n",
    MAXV + "\n" + "9" * 100 + "\n",
    "5" * 50 + "\n" + "5" * 50 + "\n",
    "1000000000000000000000000000001\n1000000000000000000000000000000\n",
    "1\n" + MAXV + "\n",
]

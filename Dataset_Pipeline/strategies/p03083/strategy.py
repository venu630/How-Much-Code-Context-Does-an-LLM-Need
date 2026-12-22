# MASK_UNREACHABLE
from hypothesis import strategies as st

# The reference program reads stdin via os.read(0, os.fstat(0).st_size); when
# stdin is a pipe st_size is 0, so parsing fails before factorial_p is reached.
# Moreover n <= B+W <= 2*10^5 << MOD//2, so the else-branch can never execute.

EXAMPLES = [
    "2 1\n",
    "3 2\n",
    "6 9\n",
    "1 1\n",
    "1 50\n",
    "50 1\n",
    "40 40\n",
    "7 3\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        b = draw(st.integers(min_value=1, max_value=5))
        w = draw(st.integers(min_value=1, max_value=5))
    elif mode == 1:
        b = draw(st.integers(min_value=1, max_value=60))
        w = b
    elif mode == 2:
        small = draw(st.integers(min_value=1, max_value=2))
        big = draw(st.integers(min_value=1, max_value=60))
        if draw(st.booleans()):
            b, w = small, big
        else:
            b, w = big, small
    else:
        b = draw(st.integers(min_value=1, max_value=60))
        w = draw(st.integers(min_value=1, max_value=60))
    return f"{b} {w}\n"


def inputs():
    return _gen()

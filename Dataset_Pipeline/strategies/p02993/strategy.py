# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3776\n",
    "8080\n",
    "1333\n",
    "0024\n",
    "0000\n",
    "0123\n",
    "9999\n",
    "1211\n",
    "9876\n",
]


@st.composite
def _code(draw):
    mode = draw(st.integers(0, 2))
    digits = st.sampled_from("0123456789")
    if mode == 0:
        s = [draw(digits) for _ in range(4)]
    elif mode == 1:
        # Good: no two adjacent digits equal
        s = [draw(digits)]
        for _ in range(3):
            s.append(draw(st.sampled_from([c for c in "0123456789" if c != s[-1]])))
    else:
        # Bad: force one adjacent pair to be equal
        s = [draw(digits) for _ in range(4)]
        p = draw(st.integers(0, 2))
        s[p + 1] = s[p]
    return "".join(s) + "\n"


def inputs():
    return _code()

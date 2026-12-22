# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n1 2 3\n",
    "12\n161735902 211047202 430302156 450968417 628894325 707723857 731963982 822804784 880895728 923078537 971407775 982631932\n",
    "2\n1 2\n",
    "2\n1 1000000000\n",
    "5\n1 2 3 4 1000000000\n",
    "200\n" + " ".join(str(i) for i in range(1, 201)) + "\n",
    "200\n" + " ".join(str(1000000000 - 199 + i) for i in range(200)) + "\n",
    "4\n999999997 999999998 999999999 1000000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        hi = 10**9
    elif mode == 1:
        hi = max(n, draw(st.integers(min_value=n, max_value=n + 50)))
    else:
        hi = draw(st.integers(min_value=n, max_value=10**9))
    xs = draw(st.lists(st.integers(min_value=1, max_value=hi),
                       min_size=n, max_size=n, unique=True))
    xs.sort()
    return f"{n}\n" + " ".join(map(str, xs)) + "\n"


def inputs():
    return _gen()

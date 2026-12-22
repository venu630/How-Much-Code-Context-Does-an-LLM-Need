# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10**9

EXAMPLES = [
    "8\n1 4\n10 5\n3 3\n4 11\n8 9\n22 40\n8 36\n314159265 358979323\n",
    "1\n1 1\n",
    "1\n1000000000 1000000000\n",
    "3\n1 1000000000\n1000000000 1\n999999999 1000000000\n",
    "4\n2 2\n1 2\n2 1\n4 9\n",
    "5\n31622 31623\n31623 31623\n31621 31623\n999999937 999999929\n100000 100000\n",
    "2\n7 7\n6 8\n",
]


@st.composite
def _pair(draw):
    kind = draw(st.integers(0, 5))
    if kind == 0:
        a = draw(st.integers(1, 30))
        b = draw(st.integers(1, 30))
    elif kind == 1:
        a = draw(st.integers(1, MAXV))
        b = draw(st.integers(1, MAXV))
    elif kind == 2:
        a = draw(st.integers(1, MAXV))
        b = a
    elif kind == 3:
        a = draw(st.integers(MAXV - 1000, MAXV))
        b = draw(st.integers(MAXV - 1000, MAXV))
    elif kind == 4:
        r = draw(st.integers(1, 31622))
        d = draw(st.integers(-2, 2))
        a = max(1, min(MAXV, r + d))
        e = draw(st.integers(-2, 2))
        b = max(1, min(MAXV, r + e))
    else:
        # near-square products: a*b close to k^2
        k = draw(st.integers(1, MAXV))
        a = draw(st.integers(1, 1000))
        b = max(1, min(MAXV, (k * k) // a + draw(st.integers(-1, 1))))
    return a, b


@st.composite
def _inputs(draw):
    q = draw(st.integers(1, 100))
    pairs = draw(st.lists(_pair(), min_size=q, max_size=q))
    lines = [str(q)] + [f"{a} {b}" for a, b in pairs]
    return "\n".join(lines) + "\n"


def inputs():
    return _inputs()

# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 99999  # largest odd value <= 1e5

def _fmt(qs):
    return str(len(qs)) + "\n" + "".join(f"{l} {r}\n" for l, r in qs)

EXAMPLES = [
    "1\n3 7\n",
    "4\n13 13\n7 11\n7 11\n2017 2017\n",
    "6\n1 53\n13 91\n37 55\n19 51\n73 91\n13 49\n",
    "1\n1 1\n",
    "1\n1 99999\n",
    "3\n99999 99999\n1 3\n3 3\n",
    "5\n1 1\n3 5\n5 5\n99997 99999\n50001 99999\n",
]

@st.composite
def _odd_pair(draw):
    r = 2 * draw(st.integers(0, MAXV // 2)) + 1
    mode = draw(st.integers(0, 9))
    if mode < 7:
        lo = max(1, r - 2000)
        l = 2 * draw(st.integers((lo - 1) // 2, (r - 1) // 2)) + 1
    else:
        l = 2 * draw(st.integers(0, (r - 1) // 2)) + 1
    return (l, r)

@st.composite
def _gen(draw):
    qs = draw(st.lists(_odd_pair(), min_size=1, max_size=200))
    return _fmt(qs)

def inputs():
    return _gen()

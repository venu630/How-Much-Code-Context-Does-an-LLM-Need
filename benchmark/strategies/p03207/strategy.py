# MASK_UNREACHABLE
from hypothesis import strategies as st

def _fmt(ps):
    return f"{len(ps)}\n" + "".join(f"{p}\n" for p in ps)

EXAMPLES = [
    "3\n4980\n7980\n6980\n",
    "4\n4320\n4320\n4320\n4320\n",
    "2\n100\n100\n",
    "2\n10000\n10000\n",
    "10\n" + "10000\n" * 10,
    "10\n" + "100\n" * 10,
    "2\n100\n10000\n",
    "5\n102\n9998\n500\n9998\n100\n",
]

even_price = st.integers(min_value=50, max_value=5000).map(lambda x: 2 * x)
boundary_price = st.sampled_from([100, 102, 9998, 10000])

@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=10))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        ps = draw(st.lists(even_price, min_size=n, max_size=n))
    elif mode == 1:
        ps = draw(st.lists(st.one_of(boundary_price, even_price), min_size=n, max_size=n))
    else:
        v = draw(st.one_of(boundary_price, even_price))
        ps = [v] * n
    return _fmt(ps)

def inputs():
    return _gen()

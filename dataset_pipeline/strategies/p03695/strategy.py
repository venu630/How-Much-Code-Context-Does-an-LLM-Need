# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4\n2100 2500 2700 2700\n",
    "5\n1100 1900 2800 3200 3200\n",
    "20\n800 810 820 830 840 850 860 870 880 890 900 910 920 930 940 950 960 970 980 990\n",
    "1\n1\n",
    "1\n3200\n",
    "3\n3200 3599 3400\n",
    "8\n1 400 800 1200 1600 2000 2400 2800\n",
    "10\n399 799 1199 1599 1999 2399 2799 3199 3200 3599\n",
    "100\n" + " ".join(str(3200 + (i % 400)) for i in range(100)) + "\n",
]

_boundary = [1, 399, 400, 799, 800, 1199, 1200, 1599, 1600, 1999, 2000,
             2399, 2400, 2799, 2800, 3199, 3200, 3599]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        val = st.integers(min_value=1, max_value=3599)
    elif mode == 1:
        val = st.sampled_from(_boundary)
    elif mode == 2:
        val = st.one_of(st.integers(min_value=3200, max_value=3599),
                        st.integers(min_value=1, max_value=3199))
    else:
        val = st.integers(min_value=3200, max_value=3599)
    a = draw(st.lists(val, min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()

from hypothesis import strategies as st

EXAMPLES = [
    "725\n",
    "1600\n",
    "400\n",
    "1999\n",
    "600\n",
    "799\n",
    "1000\n",
    "1399\n",
    "1800\n",
    "999\n",
]

_BOUNDARIES = [400, 599, 600, 799, 800, 999, 1000, 1199, 1200, 1399,
               1400, 1599, 1600, 1799, 1800, 1999]


def inputs():
    s = st.one_of(
        st.integers(min_value=600, max_value=1999),
        st.integers(min_value=400, max_value=1999),
        st.sampled_from(_BOUNDARIES),
    )
    return s.map(lambda x: f"{x}\n")

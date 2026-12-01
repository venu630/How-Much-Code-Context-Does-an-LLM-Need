from hypothesis import strategies as st

EXAMPLES = [
    "1905\n",
    "0112\n",
    "1700\n",
    "0000\n",
    "1212\n",
    "1313\n",
    "9999\n",
    "0113\n",
    "1301\n",
    "1200\n",
]


def _half():
    special = st.sampled_from(["00", "01", "09", "10", "11", "12", "13", "19", "20", "99"])
    anyh = st.integers(min_value=0, max_value=99).map(lambda x: "%02d" % x)
    valid_month = st.integers(min_value=1, max_value=12).map(lambda x: "%02d" % x)
    return st.one_of(special, anyh, valid_month)


@st.composite
def _gen(draw):
    a = draw(_half())
    b = draw(_half())
    return a + b + "\n"


def inputs():
    return _gen()

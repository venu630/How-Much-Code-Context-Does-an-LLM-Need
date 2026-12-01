# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "SENW\n",
    "NSNNSNSN\n",
    "NNEW\n",
    "W\n",
    "N\n",
    "NS\n",
    "EW\n",
    "N" * 1000 + "\n",
    "NSEW" * 250 + "\n",
    "NNNNSE\n",
]


@st.composite
def _gen(draw):
    subset = draw(
        st.lists(st.sampled_from("NWSE"), min_size=1, max_size=4, unique=True)
    )
    n = draw(st.integers(min_value=1, max_value=draw(st.sampled_from([4, 20, 200, 1000]))))
    s = draw(st.lists(st.sampled_from(subset), min_size=n, max_size=n))
    return "".join(s) + "\n"


def inputs():
    return _gen()

# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1\nSRS\n",
    "2\nRRSRSSSSR\n",
    "3\nSRSRRSRRRSRRRR\n",
    "1\nS\n",
    "1\nR\n",
    "4\nSSSSSSSS\n",
    "5\nRRRRRRRRRRRRRRRRRRRR\n",
    "6\nSRSRSRSRSR\n",
    "7\nRS\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=7))
    maxlen = max(1, min(200, 20000 // (3 ** n)))
    length = draw(st.integers(min_value=1, max_value=maxlen))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        t = "S" * length
    elif mode == 1:
        t = "R" * length
    else:
        t = "".join(draw(st.lists(st.sampled_from("SR"), min_size=length, max_size=length)))
    return f"{n}\n{t}\n"


def inputs():
    return _gen()

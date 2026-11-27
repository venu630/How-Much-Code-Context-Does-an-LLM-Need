# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1214\n4\n",
    "3\n157\n",
    "299792458\n9460730472580800\n",
    "1\n1\n",
    "1111\n4\n",
    "1111\n2\n",
    "1112\n3\n",
    "1112\n1000000000000000000\n",
    "9\n1000000000000000000\n",
    "1" * 99 + "9" + "\n" + "100\n",
    "1" * 100 + "\n" + "100\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        s = "1" * n
    elif mode == 1:
        lead = draw(st.integers(min_value=0, max_value=n - 1))
        rest = draw(st.text(alphabet="123456789", min_size=n - lead, max_size=n - lead))
        s = "1" * lead + rest
    else:
        s = draw(st.text(alphabet="123456789", min_size=n, max_size=n))
    if set(s) == {"1"}:
        k = draw(st.integers(min_value=1, max_value=len(s)))
    else:
        k = draw(st.one_of(
            st.integers(min_value=1, max_value=len(s) + 2),
            st.integers(min_value=1, max_value=10**18),
            st.just(10**18),
        ))
    return f"{s}\n{k}\n"


def inputs():
    return _gen()

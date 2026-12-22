# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1500 2000 1600 3 2\n",
    "1500 2000 1900 3 2\n",
    "1500 2000 500 90000 100000\n",
    "1 1 1 1 1\n",
    "5000 5000 5000 100000 100000\n",
    "5000 5000 1 100000 1\n",
    "1 5000 2500 1 100000\n",
    "5000 1 2500 100000 100000\n",
]


@st.composite
def _gen(draw):
    price = st.one_of(st.sampled_from([1, 2, 2500, 4999, 5000]), st.integers(1, 5000))
    a = draw(price)
    b = draw(price)
    c = draw(price)
    cnt = st.one_of(
        st.integers(1, 10),
        st.integers(1, 1000),
        st.sampled_from([1, 99999, 100000]),
        st.integers(1, 100000),
    )
    x = draw(cnt)
    y = draw(cnt)
    return f"{a} {b} {c} {x} {y}\n"


def inputs():
    return _gen()

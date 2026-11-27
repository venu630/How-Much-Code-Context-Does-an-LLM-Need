# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "10 0 15 0 30\n",
    "10 0 12 0 120\n",
    "0 0 0 1 1\n",
    "0 0 23 59 1\n",
    "0 0 23 59 1439\n",
    "23 58 23 59 1\n",
    "5 59 6 0 1\n",
    "12 30 18 45 100\n",
]


@st.composite
def _gen(draw):
    t1 = draw(st.integers(0, 1438))
    t2 = draw(st.integers(t1 + 1, 1439))
    d = t2 - t1
    k = draw(st.one_of(st.just(1), st.just(d), st.integers(1, d)))
    h1, m1 = divmod(t1, 60)
    h2, m2 = divmod(t2, 60)
    return f"{h1} {m1} {h2} {m2} {k}\n"


def inputs():
    return _gen()

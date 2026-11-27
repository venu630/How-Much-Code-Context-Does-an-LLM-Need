# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 2\n4 1 5\n",
    "13 17\n29 7 5 7 9 51 7 13 8 55 42 9 81\n",
    "10 400000000\n1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\n",
    "1 2\n1\n",
    "1 2\n2\n",
    "1 1000000000\n1000000000\n",
    "5 1000000000\n1 1 1 1 1\n",
    "200 2\n" + " ".join(["2"] * 200) + "\n",
    "200 3\n" + " ".join(str(i % 7 + 1) for i in range(200)) + "\n",
    "6 7\n7 14 21 1 6 1000000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 200)))
    m = draw(st.one_of(
        st.integers(2, 10),
        st.integers(2, 1000),
        st.integers(2, 10**9),
        st.just(10**9),
    ))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        elem = st.integers(1, 10**9)
    elif mode == 1:
        elem = st.integers(1, 20)
    elif mode == 2:
        k = draw(st.integers(1, max(1, 10**9 // m)))
        elem = st.integers(1, k).map(lambda x: x * m)
        elem = st.one_of(elem, st.integers(1, 10**9))
    else:
        v = draw(st.integers(1, 10**9))
        elem = st.just(v)
    a = draw(st.lists(elem, min_size=n, max_size=n))
    return f"{n} {m}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()

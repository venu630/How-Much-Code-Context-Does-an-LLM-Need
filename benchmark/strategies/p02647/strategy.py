# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "5 1\n1 0 0 1 0\n",
    "5 2\n1 0 0 1 0\n",
    "1 1\n0\n",
    "1 200000\n1\n",
    "3 1\n0 0 0\n",
    "4 200000\n4 4 4 4\n",
    "10 3\n0 10 0 0 5 0 0 0 0 1\n",
    "200 200000\n" + " ".join("0" for _ in range(200)) + "\n",
    "200 2\n" + " ".join(str(i % 201) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    k = draw(st.one_of(
        st.integers(min_value=1, max_value=5),
        st.integers(min_value=1, max_value=200000),
        st.just(200000),
    ))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        a = draw(st.lists(st.integers(min_value=0, max_value=n), min_size=n, max_size=n))
    elif mode == 1:
        a = draw(st.lists(st.integers(min_value=0, max_value=min(n, 2)), min_size=n, max_size=n))
    elif mode == 2:
        a = [0] * n
    else:
        a = draw(st.lists(st.sampled_from([0, n]), min_size=n, max_size=n))
    return f"{n} {k}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()

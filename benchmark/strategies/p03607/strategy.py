# MASK_UNREACHABLE
import hypothesis.strategies as st


def _fmt(a):
    return str(len(a)) + "\n" + "".join(f"{x}\n" for x in a)


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        k = draw(st.integers(min_value=1, max_value=10))
        pool = draw(st.lists(st.integers(min_value=1, max_value=10**9), min_size=k, max_size=k))
        a = draw(st.lists(st.sampled_from(pool), min_size=n, max_size=n))
    elif mode == 1:
        a = draw(st.lists(st.integers(min_value=1, max_value=10), min_size=n, max_size=n))
    else:
        a = draw(st.lists(st.integers(min_value=1, max_value=10**9), min_size=n, max_size=n))
    return _fmt(a)


def inputs():
    return _gen()


EXAMPLES = [
    "3\n6\n2\n6\n",
    "4\n2\n5\n5\n2\n",
    "6\n12\n22\n16\n22\n18\n12\n",
    "1\n1\n",
    "1\n1000000000\n",
    "5\n7\n7\n7\n7\n7\n",
    "4\n1000000000\n1000000000\n1\n1\n",
    _fmt(list(range(1, 201))),
]

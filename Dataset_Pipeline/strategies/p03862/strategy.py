# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "3 3\n2 2 2\n",
    "6 1\n1 6 1 2 0 4\n",
    "5 9\n3 1 4 1 5\n",
    "2 0\n5 5\n",
    "2 0\n0 0\n",
    "2 1000000000\n1000000000 1000000000\n",
    "4 3\n10 1 0 7\n",
    "5 0\n1000000000 1000000000 1000000000 1000000000 1000000000\n",
    "3 5\n100 0 100\n",
    "200 7\n" + " ".join(str((i * 37) % 23) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 5), st.integers(2, 200)))
    mode = draw(st.sampled_from(["small", "big", "mixed"]))
    if mode == "small":
        x = draw(st.integers(0, 15))
        vals = st.integers(0, 20)
    elif mode == "big":
        x = draw(st.integers(0, 10**9))
        vals = st.integers(0, 10**9)
    else:
        x = draw(st.one_of(st.just(0), st.integers(0, 100), st.integers(0, 10**9)))
        vals = st.one_of(st.just(0), st.integers(0, 100), st.integers(0, 10**9), st.just(10**9))
    a = draw(st.lists(vals, min_size=n, max_size=n))
    if draw(st.booleans()) and x < 10**9:
        a[0] = draw(st.integers(x + 1, 10**9))
    return f"{n} {x}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()

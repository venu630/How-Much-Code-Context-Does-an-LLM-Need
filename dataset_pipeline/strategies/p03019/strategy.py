# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "2 100\n85 2 3\n60 1 1\n",
    "2 100\n85 2 3\n60 10 10\n",
    "1 100000\n31415 2718 2818\n",
    "10 1000\n451 4593 6263\n324 310 6991\n378 1431 7068\n71 1757 9218\n204 3676 4328\n840 6221 9080\n684 1545 8511\n709 5467 8674\n862 6504 9835\n283 4965 9980\n",
    "1 1\n0 1 1\n",
    "1 1\n1 1 1\n",
    "3 100000\n100000 100000 100000\n100000 1 100000\n0 1 100000\n",
    "4 10\n0 5 5\n0 1 2\n0 3 7\n0 1 1\n",
    "3 5\n5 1 1\n5 2 100000\n5 100000 100000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=draw(st.sampled_from([1, 3, 10, 50, 200]))))
    x = draw(st.one_of(st.integers(1, 10), st.integers(1, 1000), st.integers(1, 100000),
                       st.just(100000), st.just(1)))
    maxc = draw(st.sampled_from([1, 10, 1000, 100000]))
    lines = [f"{n} {x}"]
    for _ in range(n):
        b = draw(st.one_of(st.integers(0, x), st.just(0), st.just(x)))
        l = draw(st.integers(1, maxc))
        u = draw(st.one_of(st.just(l), st.integers(l, maxc), st.integers(l, 100000)))
        lines.append(f"{b} {l} {u}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()

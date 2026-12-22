# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 4\n1 1\n2 2\n3 3\n",
    "10 500000\n1 100000\n1 100000\n1 100000\n1 100000\n1 100000\n100000 100000\n100000 100000\n100000 100000\n100000 100000\n100000 100000\n",
    "1 1\n1 1\n",
    "1 100000\n100000 100000\n",
    "5 15\n5 3\n4 3\n3 3\n2 3\n1 3\n",
    "4 1\n7 2\n7 3\n2 1\n9 5\n",
    "3 6\n2 2\n2 2\n2 2\n",
    "2 2\n100000 1\n1 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    mode = draw(st.sampled_from(["small", "full", "max"]))
    pairs = []
    for _ in range(n):
        if mode == "small":
            a = draw(st.integers(1, 10))
            b = draw(st.integers(1, 10))
        elif mode == "max":
            a = draw(st.sampled_from([1, 100000, draw(st.integers(1, 100000))]))
            b = draw(st.sampled_from([1, 100000, draw(st.integers(1, 100000))]))
        else:
            a = draw(st.integers(1, 100000))
            b = draw(st.integers(1, 100000))
        pairs.append((a, b))
    total = sum(b for _, b in pairs)
    k = draw(st.one_of(st.just(1), st.just(total), st.integers(1, total)))
    lines = ["%d %d" % (n, k)] + ["%d %d" % p for p in pairs]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()

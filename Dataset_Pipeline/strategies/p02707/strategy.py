# MASK_UNREACHABLE
import hypothesis.strategies as st


def _fmt(n, arr):
    return "%d\n%s\n" % (n, " ".join(map(str, arr)))


EXAMPLES = [
    "5\n1 1 2 2\n",
    "10\n1 1 1 1 1 1 1 1 1\n",
    "7\n1 2 3 4 5 6\n",
    "2\n1\n",
    "3\n1 2\n",
    "3\n1 1\n",
    _fmt(200, [1] * 199),
    _fmt(200, list(range(1, 200))),
    _fmt(200, [i // 2 for i in range(2, 201)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.sampled_from(["random", "star", "chain", "binary", "mixed"]))
    if mode == "star":
        arr = [1] * (n - 1)
    elif mode == "chain":
        arr = list(range(1, n))
    elif mode == "binary":
        arr = [i // 2 for i in range(2, n + 1)]
    else:
        raw = draw(st.lists(st.integers(min_value=0, max_value=10**6),
                            min_size=n - 1, max_size=n - 1))
        arr = []
        for idx, r in enumerate(raw):
            i = idx + 2
            if mode == "mixed":
                arr.append([1, i - 1, max(1, i // 2)][r % 3])
            else:
                arr.append(r % (i - 1) + 1)
    return _fmt(n, arr)


def inputs():
    return _gen()

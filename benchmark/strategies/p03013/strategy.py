import hypothesis.strategies as st


def _fmt(n, arr):
    lines = ["%d %d" % (n, len(arr))]
    lines += [str(a) for a in arr]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "6 1\n3\n",
    "10 2\n4\n5\n",
    "100 5\n1\n23\n45\n67\n89\n",
    "1 0\n",
    "2 1\n1\n",
    "2 0\n",
    "100000 0\n",
    "3 2\n1\n2\n",
    "100000 3\n1\n50000\n99999\n",
    "5 2\n1\n3\n",
]


@st.composite
def _gen(draw):
    kind = draw(st.integers(0, 9))
    if kind == 0:
        n = draw(st.integers(1, 3))
    elif kind == 1:
        n = draw(st.integers(200, 2000))
    else:
        n = draw(st.integers(2, 60))
    candidates = list(range(1, n))
    if not candidates:
        return _fmt(n, [])
    mode = draw(st.integers(0, 4))
    if mode == 0:
        arr = []
    elif mode == 1:
        # sparse
        k = draw(st.integers(0, min(5, len(candidates))))
        arr = draw(st.lists(st.sampled_from(candidates), min_size=k, max_size=k, unique=True))
    elif mode == 2:
        # dense: maybe consecutive broken steps
        arr = draw(st.lists(st.sampled_from(candidates), max_size=min(200, len(candidates)), unique=True))
    elif mode == 3:
        # every other step, possibly with a consecutive pair
        start = draw(st.integers(1, 2))
        arr = [x for x in candidates if (x - start) % 2 == 0][:200]
    else:
        arr = draw(st.lists(st.sampled_from(candidates), max_size=min(30, len(candidates)), unique=True))
    arr = sorted(set(arr))[:200]
    return _fmt(n, arr)


def inputs():
    return _gen()

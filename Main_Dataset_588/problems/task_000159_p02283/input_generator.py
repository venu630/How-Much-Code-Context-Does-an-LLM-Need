import hypothesis.strategies as st

LO = -2000000000
HI = 2000000000


def _filter_height(keys, max_nodes_on_path=100):
    # Simulate insertion; drop keys whose node would lie deeper than the limit.
    left = {}
    right = {}
    root = None
    kept = []
    for k in keys:
        if root is None:
            root = k
            kept.append(k)
            continue
        cur = root
        depth = 1
        parent = None
        while cur is not None:
            parent = cur
            depth += 1
            if k < cur:
                cur = left.get(cur)
            else:
                cur = right.get(cur)
        if depth > max_nodes_on_path:
            continue
        if k < parent:
            left[parent] = k
        else:
            right[parent] = k
        kept.append(k)
    return kept


def _build(keys, print_positions):
    # print_positions: sorted list of indices (0..len(keys)) after which to print
    ops = []
    pp = sorted(print_positions)
    j = 0
    for i, k in enumerate(keys):
        ops.append("insert %d" % k)
        while j < len(pp) and pp[j] == i + 1:
            ops.append("print")
            j += 1
    while j < len(pp):
        ops.append("print")
        j += 1
    return "%d\n" % len(ops) + "\n".join(ops) + "\n"


@st.composite
def _gen(draw):
    mode = draw(st.sampled_from(["random", "small", "sorted", "rev", "zigzag", "extreme"]))
    n = draw(st.integers(min_value=1, max_value=180))
    if mode == "small":
        keys = draw(st.lists(st.integers(-50, 50), min_size=1, max_size=min(n, 101), unique=True))
    elif mode == "extreme":
        pool = st.one_of(st.integers(LO, LO + 20), st.integers(HI - 20, HI), st.integers(-5, 5))
        keys = draw(st.lists(pool, min_size=1, max_size=min(n, 60), unique=True))
    else:
        keys = draw(st.lists(st.integers(LO, HI), min_size=1, max_size=n, unique=True))
        if mode == "sorted":
            keys = sorted(keys)
        elif mode == "rev":
            keys = sorted(keys, reverse=True)
        elif mode == "zigzag":
            s = sorted(keys)
            z = []
            a, b = 0, len(s) - 1
            while a <= b:
                z.append(s[a]); a += 1
                if a <= b:
                    z.append(s[b]); b -= 1
            keys = z
    keys = _filter_height(keys, 100)
    m = len(keys)
    np_ = draw(st.integers(1, 10))
    positions = draw(st.lists(st.integers(1, m), min_size=np_, max_size=np_))
    if draw(st.booleans()):
        positions[-1] = m
    return _build(keys, positions)


def inputs():
    return _gen()


EXAMPLES = [
    "8\ninsert 30\ninsert 88\ninsert 12\ninsert 1\ninsert 20\ninsert 17\ninsert 25\nprint\n",
    "2\ninsert 5\nprint\n",
    "3\ninsert -2000000000\ninsert 2000000000\nprint\n",
    "6\ninsert 0\nprint\ninsert -1\nprint\ninsert 1\nprint\n",
    _build(list(range(1, 101)), [100]),
    _build(list(range(100, 0, -1)), [50, 100]),
    _build([50, 25, 75, 12, 37, 62, 87, 6, 18, 31, 43, 56, 68, 81, 93], [1, 3, 7, 15, 15, 15, 15, 15, 15, 15]),
    _build([(i * 7919) % 211 - 105 for i in range(200)], [200]),
    "4\ninsert 3\ninsert 1\ninsert 2\nprint\n",
]

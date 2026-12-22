# MASK_UNREACHABLE
import hypothesis.strategies as st


def _fmt(n, rows):
    lines = [f"{n} {len(rows)}"]
    for p, y in rows:
        lines.append(f"{p} {y}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "2 3\n1 32\n2 63\n1 12\n",
    "2 3\n2 55\n2 77\n2 99\n",
    "1 1\n1 1\n",
    "1 1\n1 1000000000\n",
    "100000 1\n100000 1000000000\n",
    "5 5\n5 5\n4 4\n3 3\n2 2\n1 1\n",
    _fmt(1, [(1, 1000000000 - i) for i in range(200)]),
    _fmt(100000, [((i * 7919) % 100000 + 1, (i * 104729) % 1000000000 + 1) for i in range(200)]),
    "3 4\n1 999999999\n1 1\n3 500\n1 2\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(min_value=1, max_value=5),
        st.integers(min_value=1, max_value=200),
        st.integers(min_value=99990, max_value=100000),
    ))
    m = draw(st.one_of(
        st.integers(min_value=1, max_value=5),
        st.integers(min_value=1, max_value=200),
    ))
    ys = draw(st.one_of(
        st.lists(st.integers(min_value=1, max_value=10**9), min_size=m, max_size=m, unique=True),
        st.lists(st.integers(min_value=1, max_value=300), min_size=m, max_size=m, unique=True),
        st.lists(st.integers(min_value=10**9 - 300, max_value=10**9), min_size=m, max_size=m, unique=True),
    ))
    k = draw(st.integers(min_value=1, max_value=min(n, 10)))
    pool = draw(st.lists(st.integers(min_value=1, max_value=n), min_size=k, max_size=k))
    ps = draw(st.one_of(
        st.lists(st.sampled_from(pool), min_size=m, max_size=m),
        st.lists(st.integers(min_value=1, max_value=n), min_size=m, max_size=m),
    ))
    return _fmt(n, list(zip(ps, ys)))


def inputs():
    return _gen()

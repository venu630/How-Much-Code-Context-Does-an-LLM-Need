# MASK_UNREACHABLE
import hypothesis.strategies as st


def _fmt(n, edges):
    lines = ["%d %d" % (n, len(edges))]
    for a, b in edges:
        lines.append("%d %d" % (a, b))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "4 5\n1 2\n3 4\n1 3\n2 3\n1 4\n",
    "6 5\n2 3\n1 2\n5 6\n3 4\n4 5\n",
    "2 1\n1 2\n",
    "3 3\n1 2\n2 3\n1 3\n",
    "5 1\n2 5\n",
    "4 6\n1 2\n1 3\n1 4\n2 3\n2 4\n3 4\n",
    _fmt(200, [(i, i + 1) for i in range(1, 200)]),
    _fmt(20, [(a, b) for a in range(1, 21) for b in range(a + 1, 21)][:190]),
]


@st.composite
def _graph(draw):
    n = draw(st.integers(min_value=2, max_value=40))
    all_pairs = [(a, b) for a in range(1, n + 1) for b in range(a + 1, n + 1)]
    max_m = min(len(all_pairs), 200)
    m = draw(st.integers(min_value=1, max_value=max_m))
    idxs = draw(
        st.lists(
            st.integers(min_value=0, max_value=len(all_pairs) - 1),
            min_size=m,
            max_size=m,
            unique=True,
        )
    )
    edges = [all_pairs[i] for i in idxs]
    return _fmt(n, edges)


def inputs():
    return _graph()

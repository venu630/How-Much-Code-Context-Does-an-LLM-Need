# MASK_UNREACHABLE
from hypothesis import strategies as st


@st.composite
def _gen(draw):
    A = draw(st.integers(1, 200) | st.integers(1, 3))
    B = draw(st.integers(1, 200) | st.integers(1, 3))
    M = draw(st.integers(1, 200) | st.integers(1, 3))
    hi = draw(st.sampled_from([5, 100, 100000]))
    a = draw(st.lists(st.integers(1, hi), min_size=A, max_size=A))
    b = draw(st.lists(st.integers(1, hi), min_size=B, max_size=B))
    lines = [f"{A} {B} {M}", " ".join(map(str, a)), " ".join(map(str, b))]
    for _ in range(M):
        x = draw(st.integers(1, A))
        y = draw(st.integers(1, B))
        cap = min(100000, a[x - 1] + b[y - 1])
        c = draw(st.integers(1, cap) | st.just(cap))
        lines.append(f"{x} {y} {c}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()


EXAMPLES = [
    "2 3 1\n3 3\n3 3 3\n1 2 1\n",
    "1 1 2\n10\n10\n1 1 5\n1 1 10\n",
    "2 2 1\n3 5\n3 5\n2 2 2\n",
    "1 1 1\n1\n1\n1 1 1\n",
    "1 1 1\n100000\n100000\n1 1 100000\n",
    "3 3 3\n1 100000 5\n100000 1 7\n2 1 100000\n1 2 2\n3 3 12\n",
    "4 2 2\n7 7 7 7\n9 9\n4 2 16\n1 1 1\n",
]

# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 5\n1 WA\n1 AC\n2 WA\n2 AC\n2 WA\n",
    "100000 3\n7777 AC\n7777 AC\n7777 AC\n",
    "6 0\n",
    "1 0\n",
    "1 1\n1 WA\n",
    "1 1\n1 AC\n",
    "3 6\n1 WA\n1 WA\n2 WA\n1 AC\n3 AC\n2 WA\n",
    "100000 4\n100000 WA\n1 WA\n100000 AC\n1 WA\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 200), st.integers(1, 100000)))
    m = draw(st.one_of(st.just(0), st.integers(0, 10), st.integers(0, 200)))
    k = draw(st.integers(1, min(n, 8)))
    small = draw(st.booleans())
    pool = draw(st.lists(st.integers(1, n), min_size=k, max_size=k))
    lines = [f"{n} {m}"]
    for _ in range(m):
        if small:
            p = draw(st.sampled_from(pool))
        else:
            p = draw(st.integers(1, n))
        s = draw(st.sampled_from(["AC", "WA"]))
        lines.append(f"{p} {s}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()

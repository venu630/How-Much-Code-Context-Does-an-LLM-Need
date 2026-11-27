# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1\n24 30\n",
    "2\n6 8\n3 3\n",
    "1\n1 1\n",
    "1\n100000 100000\n",
    "1\n1 100000\n",
    "3\n1 1\n2 2\n100000 100000\n",
    "2\n50001 100000\n1 50000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["random", "edges", "small"]))
    if mode == "small":
        hi = draw(st.integers(min_value=n * 2, max_value=max(n * 2, 1000)))
    else:
        hi = 100000

    # 2n distinct cut points in [1, hi+1]; pair them up into
    # half-open intervals [a, b), so segments never overlap.
    pts = draw(
        st.sets(
            st.integers(min_value=1, max_value=hi + 1),
            min_size=2 * n,
            max_size=2 * n,
        )
    )
    pts = sorted(pts)
    segs = []
    for i in range(n):
        a = pts[2 * i]
        b = pts[2 * i + 1]
        segs.append((a, b - 1))

    if mode == "edges" and segs:
        l0, r0 = segs[0]
        segs[0] = (1, r0)
        lk, rk = segs[-1]
        segs[-1] = (lk, min(hi, 100000))

    order = draw(st.permutations(list(range(n))))
    lines = [str(n)] + [f"{segs[i][0]} {segs[i][1]}" for i in order]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()

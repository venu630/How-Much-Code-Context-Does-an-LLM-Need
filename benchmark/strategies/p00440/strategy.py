# MASK_UNREACHABLE
import hypothesis.strategies as st


def _fmt(datasets):
    lines = []
    for n, cards in datasets:
        lines.append(f"{n} {len(cards)}")
        for c in cards:
            lines.append(str(c))
    lines.append("0 0")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "7 5\n6\n2\n4\n7\n1\n7 5\n6\n2\n0\n4\n7\n0 0\n",
    "1 1\n0\n0 0\n",
    "1 1\n1\n0 0\n",
    "3 3\n0\n1\n3\n0 0\n",
    "10 6\n0\n1\n2\n4\n5\n6\n10 5\n0\n2\n4\n6\n8\n0 0\n",
    "200 200\n" + "\n".join(["0"] + [str(i) for i in range(1, 200) if i != 100]) + "\n0 0\n",
    "8 7\n0\n1\n2\n3\n5\n6\n8\n5 4\n0\n1\n2\n3\n6 3\n0\n2\n5\n0 0\n",
    "200 199\n" + "\n".join(str(i) for i in range(1, 200)) + "\n0 0\n",
]


@st.composite
def _dataset(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    has_blank = draw(st.integers(0, 3)) > 0
    mode = draw(st.integers(0, 2))
    perm = draw(st.permutations(list(range(1, n + 1))))
    maxk_vals = n - 1 if has_blank else n
    if maxk_vals <= 0:
        vals = []
    elif mode == 0:
        m = draw(st.integers(0 if has_blank else 1, maxk_vals))
        vals = perm[:m]
    else:
        removals = draw(st.integers(0, max(0, min(maxk_vals, max(1, n // 4)))))
        removals = max(removals, n - maxk_vals)
        removed = set(perm[:removals])
        vals = [v for v in range(1, n + 1) if v not in removed]
        if not has_blank and not vals:
            vals = [perm[0]]
    cards = list(vals)
    if has_blank:
        cards.append(0)
    if not cards:
        cards = [perm[0]]
    cards = draw(st.permutations(cards))
    return (n, list(cards))


@st.composite
def _inputs(draw):
    t = draw(st.integers(1, 5))
    ds = [draw(_dataset()) for _ in range(t)]
    return _fmt(ds)


def inputs():
    return _inputs()

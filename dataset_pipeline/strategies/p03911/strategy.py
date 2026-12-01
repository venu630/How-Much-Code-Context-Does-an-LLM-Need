# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, m, rows):
    lines = [f"{n} {m}"]
    for r in rows:
        lines.append(" ".join(map(str, [len(r)] + list(r))))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "4 6\n3 1 2 3\n2 4 2\n2 4 6\n1 6\n",
    "4 4\n2 1 2\n2 1 2\n1 3\n2 4 3\n",
    "2 1\n1 1\n1 1\n",
    "2 2\n1 1\n1 2\n",
    "3 5\n1 5\n1 5\n1 5\n",
    "5 10\n2 1 2\n2 2 3\n2 3 4\n2 4 5\n2 6 7\n",
    "3 3\n3 1 2 3\n1 2\n1 3\n",
    _fmt(200, 200, [[i + 1, i + 2] if i < 199 else [200] for i in range(200)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 60))
    m = draw(st.integers(1, 60))
    mode = draw(st.integers(0, 2))
    rows = []
    for i in range(n):
        kmax = min(m, 6)
        k = draw(st.integers(1, kmax))
        langs = draw(st.lists(st.integers(1, m), min_size=k, max_size=k, unique=True))
        rows.append(langs)
    if mode == 0:
        # bias toward connectivity: chain participants via shared language
        for i in range(1, n):
            prev = rows[i - 1][0]
            if prev not in rows[i]:
                rows[i][-1] = prev
                # ensure distinct
                seen = []
                for x in rows[i]:
                    if x not in seen:
                        seen.append(x)
                rows[i] = seen
    return _fmt(n, m, rows)


def inputs():
    return _gen()

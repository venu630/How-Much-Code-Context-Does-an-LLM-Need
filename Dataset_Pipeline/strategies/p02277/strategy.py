import hypothesis.strategies as st

SUITS = "SHCD"


def _fmt(cards):
    lines = [str(len(cards))]
    for s, v in cards:
        lines.append(f"{s} {v}")
    return "\n".join(lines) + "\n"


@st.composite
def _gen(draw):
    maxv = draw(st.sampled_from([1, 2, 3, 5, 10, 50, 1000, 10**9]))
    cap = min(200, 4 * maxv)
    lo = draw(st.sampled_from([1, 2, 2, 3]))
    lo = min(lo, cap)
    cards = draw(
        st.lists(
            st.tuples(st.sampled_from(SUITS), st.integers(min_value=1, max_value=maxv)),
            min_size=lo,
            max_size=cap,
            unique=True,
        )
    )
    order = draw(st.sampled_from(["asis", "asis", "asc", "desc"]))
    if order == "asc":
        cards = sorted(cards, key=lambda c: c[1])
    elif order == "desc":
        cards = sorted(cards, key=lambda c: -c[1])
    return _fmt(cards)


def inputs():
    return _gen()


EXAMPLES = [
    "6\nD 3\nH 2\nD 1\nS 3\nD 2\nC 1\n",
    "2\nS 1\nH 1\n",
    "1\nS 1000000000\n",
    "4\nS 1\nH 1\nC 1\nD 1\n",
    "3\nD 1000000000\nH 1\nS 500000000\n",
    _fmt([(SUITS[i % 4], i // 4 + 1) for i in range(200)]),
    _fmt([(SUITS[i % 4], 200 - i) for i in range(200)]),
    _fmt([(SUITS[(i * 7) % 4], (i * 37) % 50 + 1) for i in range(200)]),
    "5\nS 5\nS 4\nS 3\nS 2\nS 1\n",
]

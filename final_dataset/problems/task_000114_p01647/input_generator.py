import hypothesis.strategies as st

SUITS = "SHDC"
RANKS = "23456789TJQKA"
DECK = [s + r for s in SUITS for r in RANKS]


def _fmt(cards):
    return "%s %s\n%s %s\n%s %s %s\n" % tuple(cards)


EXAMPLES = [
    "SA SK\nDA CA\nSQ SJ ST\nSA HA\nD2 C3\nH4 S5 DA\nHA D9\nH6 C9\nH3 H4 H5\n#\n",
    "SA SK\nDA CA\nSQ SJ ST\n#\n",
    "S2 H2\nD2 C2\nS3 H3 D3\n#\n",
    "SA HA\nDA CA\nSK HK DK\n#\n",
    "S2 S3\nH2 H3\nD4 C5 S6\n#\n",
    "S7 H8\nD7 C8\nS9 HT DJ\n#\n",
    "SA S5\nHA H5\nS2 S3 S4\n#\n",
    "C2 D7\nHK SQ\nC9 DT H4\n#\n",
]


@st.composite
def _dataset(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        idx = draw(st.lists(st.integers(0, 51), min_size=7, max_size=7, unique=True))
        cards = [DECK[i] for i in idx]
    elif mode == 1:
        # Concentrate ranks to create pairs/trips/quads.
        ranks = draw(st.lists(st.sampled_from(RANKS[:4]), min_size=7, max_size=7))
        pool = []
        used = set()
        for r in ranks:
            choices = [s + r for s in SUITS if s + r not in used]
            if not choices:
                choices = [c for c in DECK if c not in used]
            c = draw(st.sampled_from(choices))
            used.add(c)
            pool.append(c)
        cards = pool
    elif mode == 2:
        # Same suit heavy (flush / straight flush)
        suit = draw(st.sampled_from(SUITS))
        same = [suit + r for r in RANKS]
        k = draw(st.integers(3, 7))
        pick = draw(st.lists(st.sampled_from(same), min_size=k, max_size=k, unique=True))
        rest_pool = [c for c in DECK if c not in pick]
        rest = draw(st.lists(st.sampled_from(rest_pool), min_size=7 - k, max_size=7 - k, unique=True))
        cards = draw(st.permutations(pick + rest))
    else:
        # Near-straight ranks
        start = draw(st.integers(0, 8))
        rs = RANKS[start:start + 5] + RANKS[(start + 5) % 13] + RANKS[(start + 7) % 13]
        used = set()
        cards = []
        for r in rs:
            choices = [s + r for s in SUITS if s + r not in used]
            c = draw(st.sampled_from(choices))
            used.add(c)
            cards.append(c)
        cards = draw(st.permutations(cards))
    return _fmt(cards)


@st.composite
def _inputs(draw):
    n = draw(st.integers(1, 2))
    parts = [draw(_dataset()) for _ in range(n)]
    return "".join(parts) + "#\n"


def inputs():
    return _inputs()

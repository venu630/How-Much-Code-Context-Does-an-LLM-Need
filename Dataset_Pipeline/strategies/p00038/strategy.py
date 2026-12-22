import hypothesis.strategies as st

def _fmt(hands):
    return "".join(",".join(map(str, h)) + "\n" for h in hands)

@st.composite
def _hand(draw):
    kind = draw(st.sampled_from(["four", "full", "three", "two", "one", "straight", "astraight", "wrap", "random", "null"]))
    ranks = st.integers(1, 13)
    if kind == "four":
        a, b = draw(st.lists(ranks, min_size=2, max_size=2, unique=True))
        cards = [a]*4 + [b]
    elif kind == "full":
        a, b = draw(st.lists(ranks, min_size=2, max_size=2, unique=True))
        cards = [a]*3 + [b]*2
    elif kind == "three":
        a, b, c = draw(st.lists(ranks, min_size=3, max_size=3, unique=True))
        cards = [a]*3 + [b, c]
    elif kind == "two":
        a, b, c = draw(st.lists(ranks, min_size=3, max_size=3, unique=True))
        cards = [a, a, b, b, c]
    elif kind == "one":
        a, b, c, d = draw(st.lists(ranks, min_size=4, max_size=4, unique=True))
        cards = [a, a, b, c, d]
    elif kind == "straight":
        s = draw(st.integers(1, 9))
        cards = list(range(s, s+5))
    elif kind == "astraight":
        cards = [10, 11, 12, 13, 1]
    elif kind == "wrap":
        s = draw(st.integers(10, 13))
        cards = [((s - 1 + i) % 13) + 1 for i in range(5)]
    elif kind == "null":
        cards = draw(st.lists(ranks, min_size=5, max_size=5, unique=True))
    else:
        while True:
            cards = draw(st.lists(ranks, min_size=5, max_size=5))
            if max(cards.count(x) for x in cards) <= 4:
                break
    return list(draw(st.permutations(cards)))

@st.composite
def _inputs(draw):
    hands = draw(st.lists(_hand(), min_size=1, max_size=50))
    return _fmt(hands)

def inputs():
    return _inputs()

EXAMPLES = [
    "1,2,3,4,1\n2,3,2,3,12\n12,13,11,12,12\n7,6,7,6,7\n3,3,2,3,3\n6,7,8,9,10\n11,12,10,1,13\n11,12,13,1,2\n",
    "1,1,1,1,13\n",
    "13,1,12,10,11\n5,4,3,2,1\n9,10,11,12,13\n",
    "12,13,1,2,3\n13,1,2,3,4\n2,4,6,8,10\n",
    "1,1,13,13,13\n2,2,2,5,9\n",
    "4,4,7,7,1\n13,13,1,2,3\n",
    "1,3,5,7,9\n" * 50,
    "10,11,12,13,1\n1,2,3,4,5\n1,1,1,1,2\n2,2,3,3,3\n4,4,4,5,6\n7,7,8,8,9\n10,10,11,12,13\n1,2,3,4,6\n",
]

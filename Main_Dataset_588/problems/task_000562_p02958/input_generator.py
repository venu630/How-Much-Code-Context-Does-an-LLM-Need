import hypothesis.strategies as st


def _fmt(p):
    return f"{len(p)}\n{' '.join(map(str, p))}\n"


EXAMPLES = [
    "5\n5 2 3 4 1\n",
    "5\n2 4 3 5 1\n",
    "7\n1 2 3 4 5 6 7\n",
    "2\n2 1\n",
    "2\n1 2\n",
    "3\n3 2 1\n",
    "3\n2 3 1\n",
    "50\n" + " ".join(map(str, [50] + list(range(2, 50)) + [1])) + "\n",
    "50\n" + " ".join(map(str, list(range(50, 0, -1)))) + "\n",
    "4\n2 1 4 3\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=50))
    mode = draw(st.integers(min_value=0, max_value=5))
    p = list(range(1, n + 1))
    if mode == 0:
        # random permutation
        p = draw(st.permutations(p))
        p = list(p)
    elif mode == 1:
        # one swap involving position 0 -> YES via region
        j = draw(st.integers(min_value=1, max_value=n - 1))
        p[0], p[j] = p[j], p[0]
    elif mode == 2:
        # one swap of first two-ish (adjacent)
        p[0], p[1] = p[1], p[0]
    elif mode == 3:
        # two swaps -> mostly NO, with first position disturbed
        j = draw(st.integers(min_value=1, max_value=n - 1))
        p[0], p[j] = p[j], p[0]
        a = draw(st.integers(min_value=0, max_value=n - 1))
        b = draw(st.integers(min_value=0, max_value=n - 1))
        p[a], p[b] = p[b], p[a]
    elif mode == 4:
        # random permutation, sorted-ish: one random swap anywhere
        a = draw(st.integers(min_value=0, max_value=n - 1))
        b = draw(st.integers(min_value=0, max_value=n - 1))
        p[a], p[b] = p[b], p[a]
    else:
        # reversed
        p = p[::-1]
    # bias toward p[0] > p[1] so region is reached
    if draw(st.integers(min_value=0, max_value=9)) < 8 and p[0] < p[1]:
        p[0], p[1] = p[1], p[0]
    return _fmt(p)


def inputs():
    return _gen()

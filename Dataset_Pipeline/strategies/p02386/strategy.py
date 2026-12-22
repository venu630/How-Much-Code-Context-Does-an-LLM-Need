import hypothesis.strategies as st

def _roll(d, k):
    # k: 0 = N-ish, 1 = E-ish, 2 = spin around vertical axis
    f = list(d)
    if k == 0:
        return [f[1], f[5], f[2], f[3], f[0], f[4]]
    if k == 1:
        return [f[3], f[1], f[0], f[5], f[4], f[2]]
    return [f[0], f[2], f[4], f[1], f[3], f[5]]

def _fmt(dice):
    lines = [str(len(dice))]
    for d in dice:
        lines.append(" ".join(map(str, d)))
    return "\n".join(lines) + "\n"

@st.composite
def _die(draw, small):
    if small:
        return draw(st.lists(st.integers(0, 3), min_size=6, max_size=6))
    return draw(st.lists(st.integers(0, 100), min_size=6, max_size=6))

@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 5), st.integers(2, 30), st.integers(2, 100)))
    small = draw(st.booleans())
    dice = []
    for i in range(n):
        if dice and draw(st.integers(0, 4)) == 0:
            base = dice[draw(st.integers(0, len(dice) - 1))]
            ops = draw(st.lists(st.integers(0, 2), max_size=6))
            d = list(base)
            for k in ops:
                d = _roll(d, k)
            dice.append(d)
        else:
            dice.append(draw(_die(small)))
    mode = draw(st.integers(0, 4))
    last = list(dice[-1])
    v = draw(st.integers(0, 100)) if not small else draw(st.integers(0, 3))
    if mode == 1:
        last[0] = last[1] = v
    elif mode == 2:
        last[0] = last[1] = last[4] = last[5] = v
    elif mode == 3:
        last = [v] * 6
    elif mode == 4 and len(dice) > 1:
        # last is a rotation of a previous die, with some equal faces
        base = list(dice[0])
        base[0] = base[1] = base[4] = base[5] = v if draw(st.booleans()) else base[0]
        dice[0] = base
        ops = draw(st.lists(st.integers(0, 2), max_size=6))
        d = list(base)
        for k in ops:
            d = _roll(d, k)
        last = d
    dice[-1] = last
    return _fmt(dice)

def inputs():
    return _gen()

EXAMPLES = [
    "3\n1 2 3 4 5 6\n6 2 4 3 5 1\n6 5 4 3 2 1\n",
    "3\n1 2 3 4 5 6\n6 5 4 3 2 1\n5 4 3 2 1 6\n",
    "2\n0 0 0 0 0 0\n0 0 0 0 0 0\n",
    "2\n1 2 3 4 5 6\n7 7 1 2 7 7\n",
    "2\n7 7 1 2 7 7\n1 7 7 7 7 2\n",
    "2\n5 5 1 2 3 4\n1 2 3 4 5 6\n",
    "3\n100 100 100 100 100 100\n0 1 2 3 4 5\n9 9 8 8 9 9\n",
    "4\n1 1 2 2 3 3\n3 3 2 2 1 1\n1 2 1 2 1 2\n2 2 0 1 2 2\n",
]

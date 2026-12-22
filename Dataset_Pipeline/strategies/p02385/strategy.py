from hypothesis import strategies as st

# Face order in the input: [top, front, right, left, back, bottom]


def _roll(d, op):
    t, f, r, l, b, bo = d
    if op == 'N':
        # front comes to the top
        return [f, bo, r, l, t, b]
    if op == 'S':
        # back comes to the top
        return [b, t, r, l, bo, f]
    if op == 'E':
        # left comes to the top
        return [l, f, t, bo, b, r]
    if op == 'W':
        # right comes to the top
        return [r, f, bo, t, b, l]
    # 'R': spin around the vertical axis
    return [t, r, b, f, l, bo]


def _fmt(a, b):
    return " ".join(map(str, a)) + "\n" + " ".join(map(str, b)) + "\n"


EXAMPLES = [
    "1 2 3 4 5 6\n6 2 4 3 5 1\n",
    "1 2 3 4 5 6\n6 5 4 3 2 1\n",
    "1 2 3 4 5 6\n3 2 6 1 5 4\n",
    "1 2 3 4 5 6\n4 2 1 6 5 3\n",
    "1 2 3 4 5 6\n6 5 3 4 2 1\n",
    "0 0 0 0 0 0\n0 0 0 0 0 0\n",
    "100 100 100 100 100 100\n100 100 100 100 100 0\n",
    "1 2 3 4 5 6\n3 5 6 1 2 4\n",
    "7 7 8 8 9 9\n9 8 7 8 7 9\n",
]


@st.composite
def _gen(draw):
    vals = draw(st.one_of(
        st.integers(0, 100),
        st.integers(0, 3),
        st.sampled_from([0, 100]),
    ))
    distinct = draw(st.booleans())
    if distinct:
        d1 = draw(st.lists(st.integers(0, 100), min_size=6, max_size=6, unique=True))
    else:
        d1 = draw(st.lists(
            st.one_of(st.integers(0, 3), st.integers(0, 100), st.just(vals)),
            min_size=6, max_size=6,
        ))

    mode = draw(st.sampled_from(["rot_lr", "rot_lr", "rot", "rot", "mirror", "perm", "random"]))
    if mode == "rot_lr":
        # Bring right/left/bottom to the top, so the program must reach the E/W rolls.
        top_op = draw(st.sampled_from([['W'], ['E'], ['N', 'N'], ['S', 'S']]))
        d2 = list(d1)
        for op in top_op:
            d2 = _roll(d2, op)
        for _ in range(draw(st.integers(0, 3))):
            d2 = _roll(d2, 'R')
    elif mode == "rot":
        ops = draw(st.lists(st.sampled_from(['N', 'S', 'E', 'W', 'R']), max_size=8))
        d2 = list(d1)
        for op in ops:
            d2 = _roll(d2, op)
    elif mode == "mirror":
        # Swap opposite faces to produce the mirror image, then rotate it.
        d2 = list(d1)
        d2[2], d2[3] = d2[3], d2[2]
        ops = draw(st.lists(st.sampled_from(['N', 'S', 'E', 'W', 'R']), max_size=8))
        for op in ops:
            d2 = _roll(d2, op)
    elif mode == "perm":
        d2 = draw(st.permutations(d1))
        d2 = list(d2)
    else:
        d2 = draw(st.lists(st.integers(0, 100), min_size=6, max_size=6))
    return _fmt(d1, d2)


def inputs():
    return _gen()

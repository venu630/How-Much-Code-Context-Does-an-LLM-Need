import hypothesis.strategies as st


def _fmt(n, ops):
    lines = [f"{n} {len(ops)}"]
    for x, y in ops:
        lines.append(f"{x} {y}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 2\n1 2\n2 3\n",
    "3 3\n1 2\n2 3\n2 3\n",
    "4 4\n1 2\n2 3\n4 1\n3 4\n",
    "2 1\n1 2\n",
    "2 1\n2 1\n",
    _fmt(200, [(i, i + 1) for i in range(1, 200)]),
    _fmt(2, [(1, 2) if i % 2 == 0 else (2, 1) for i in range(200)]),
    "100000 1\n1 2\n",
    _fmt(5, [(1, 2), (3, 2), (2, 4), (2, 5), (4, 1), (5, 1), (2, 1), (1, 3)]),
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        n = draw(st.integers(2, 4))
    elif mode == 1:
        n = draw(st.integers(2, 10))
    elif mode == 2:
        n = draw(st.integers(2, 50))
    else:
        n = draw(st.integers(2, 200))
    m = draw(st.integers(1, 200))
    count = [1] * (n + 1)
    ops = []
    bias_red = draw(st.booleans())
    red_like = {1}
    for _ in range(m):
        nonempty = [i for i in range(1, n + 1) if count[i] > 0]
        cand = [i for i in nonempty if i in red_like] if bias_red else []
        if cand and draw(st.booleans()):
            x = draw(st.sampled_from(cand))
        else:
            x = draw(st.sampled_from(nonempty))
        y = draw(st.integers(1, n - 1))
        if y >= x:
            y += 1
        if x in red_like:
            red_like.add(y)
            if count[x] == 1:
                red_like.discard(x)
        count[x] -= 1
        count[y] += 1
        ops.append((x, y))
    return _fmt(n, ops)


def inputs():
    return _gen()

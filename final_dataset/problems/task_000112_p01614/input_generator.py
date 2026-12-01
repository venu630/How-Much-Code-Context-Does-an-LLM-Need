import hypothesis.strategies as st


def _fmt(phrases, mel):
    lines = [str(len(phrases))]
    for s, l, p in phrases:
        lines.append(f"{s} {l} {p}")
    lines.append(str(len(mel)))
    for w in mel:
        lines.append(str(w))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3\n4 5 15\n2 3 4\n7 8 39\n2\n6\n8\n",
    "1\n2 3 10\n2\n3\n1\n",
    "1\n1 2 1\n1\n1\n",
    "1\n392 393 393\n1\n393\n",
    _fmt([(1, 393, 393)], [393, 1, 200]),
    _fmt([(i % 50 + 1, i % 50 + 2 + (i % 7), (i * 37) % 393 + 1) for i in range(100)],
         [393 - (i * 13) % 393 for i in range(60)]),
    _fmt([(2, 3, 5), (5, 7, 11), (1, 2, 1)], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
    _fmt([(10, 11, 7), (3, 4, 2)], [393, 392, 391]),
    _fmt([(1, 2, 1)] * 5, [5, 5, 5]),
]


@st.composite
def _phrase(draw, maxlen):
    s = draw(st.integers(1, maxlen - 1))
    l = draw(st.integers(s + 1, maxlen))
    p = draw(st.integers(1, 393))
    return (s, l, p)


@st.composite
def _gen(draw):
    small = draw(st.booleans())
    maxlen = draw(st.sampled_from([5, 10, 30])) if small else 393
    n = draw(st.integers(1, 8 if small else 40))
    phrases = [draw(_phrase(maxlen)) for _ in range(n)]
    m = draw(st.integers(1, 10 if small else 40))
    wmax = draw(st.sampled_from([10, 50, 393]))
    mel = [draw(st.integers(1, wmax)) for _ in range(m)]
    return _fmt(phrases, mel)


def inputs():
    return _gen()

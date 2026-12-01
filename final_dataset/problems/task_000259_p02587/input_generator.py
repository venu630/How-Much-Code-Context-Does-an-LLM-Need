import hypothesis.strategies as st


def _fmt(pairs):
    lines = [str(len(pairs))]
    for s, c in pairs:
        lines.append(f"{s} {c}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3\nba 3\nabc 4\ncbaa 5\n",
    "2\nabcab 5\ncba 3\n",
    "4\nab 5\ncba 3\na 12\nab 10\n",
    "2\nabc 1\nab 2\n",
    "1\na 1\n",
    "1\nab 1000000000\n",
    _fmt([("ab" * 10, 1000000000 - i) for i in range(25)] + [("ba" * 10, 999999999 - i) for i in range(25)]),
    _fmt([("a" * 19 + "b", 7), ("a" * 20, 1000000000), ("ba" + "a" * 18, 3)]),
    _fmt([(chr(ord('a') + (i % 26)) + "z" * ((i % 19) + 1), i + 1) for i in range(50)]),
]


@st.composite
def _inputs(draw):
    n = draw(st.integers(min_value=1, max_value=50))
    alpha = draw(st.sampled_from(["a", "ab", "ab", "abc", "abc", "abcdefghijklmnopqrstuvwxyz"]))
    maxlen = draw(st.sampled_from([1, 3, 5, 10, 20]))
    cost_hi = draw(st.sampled_from([10, 1000, 10**9]))
    pairs = []
    for _ in range(n):
        mode = draw(st.integers(0, 3))
        if mode == 0 and pairs:
            # reverse of a previous string or its prefix/suffix to create matches
            base = draw(st.sampled_from([p[0] for p in pairs]))
            r = base[::-1]
            a = draw(st.integers(0, len(r) - 1))
            b = draw(st.integers(a + 1, len(r)))
            s = r[a:b]
            extra = draw(st.text(alphabet=alpha, min_size=0, max_size=max(0, 20 - len(s))))
            s = (s + extra)[:20] if draw(st.booleans()) else (extra + s)[-20:]
            if not s:
                s = "a"
        else:
            s = draw(st.text(alphabet=alpha, min_size=1, max_size=maxlen))
        c = draw(st.integers(1, cost_hi))
        pairs.append((s, c))
    return _fmt(pairs)


def inputs():
    return _inputs()

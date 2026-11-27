# MASK_UNREACHABLE
import hypothesis.strategies as st

AB = st.sampled_from("AB")


@st.composite
def _input(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        n = draw(st.integers(1, 5))
        m = draw(st.integers(1, 5))
    else:
        n = draw(st.integers(1, 200))
        m = draw(st.integers(1, 200))

    if draw(st.booleans()):
        s = "".join(draw(st.lists(AB, min_size=n, max_size=n)))
    else:
        # run-heavy strings, so AAA/BBB blocks show up often
        parts = []
        total = 0
        while total < n:
            c = draw(AB)
            k = draw(st.integers(1, 6))
            parts.append(c * k)
            total += k
        s = "".join(parts)[:n]

    t = "".join(draw(st.lists(AB, min_size=m, max_size=m)))

    q = draw(st.integers(1, 200 if mode else 10))
    lines = [s, t, str(q)]
    for _ in range(q):
        a = draw(st.integers(1, n))
        b = draw(st.integers(a, n))
        c = draw(st.integers(1, m))
        d = draw(st.integers(c, m))
        lines.append(f"{a} {b} {c} {d}")
    return "\n".join(lines) + "\n"


def inputs():
    return _input()


EXAMPLES = [
    "BBBAAAABA\nBBBBA\n4\n7 9 2 5\n7 9 1 4\n1 7 2 5\n1 7 2 4\n",
    "AAAAABBBBAAABBBBAAAA\nBBBBAAABBBBBBAAAAABB\n10\n2 15 2 13\n2 13 6 16\n1 13 2 20\n4 20 3 20\n1 18 9 19\n2 14 1 11\n3 20 3 15\n6 16 1 17\n4 18 8 20\n7 20 3 14\n",
    "A\nA\n1\n1 1 1 1\n",
    "A\nB\n1\n1 1 1 1\n",
    "AAA\nBBB\n3\n1 3 1 3\n1 1 1 2\n2 3 1 1\n",
    "B\nAA\n2\n1 1 1 2\n1 1 1 1\n",
    "A" * 200 + "\n" + "B" * 200 + "\n3\n1 200 1 200\n1 1 1 2\n100 150 1 1\n",
    "ABABABABAB\nBABA\n4\n1 10 1 4\n2 5 3 4\n1 1 2 2\n3 9 1 3\n",
]

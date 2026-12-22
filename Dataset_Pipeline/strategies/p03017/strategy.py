# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "7 1 3 6 7\n.#..#..\n",
    "7 1 3 7 6\n.#..#..\n",
    "15 1 3 15 13\n...#.#...#.#...\n",
    "4 1 2 3 4\n....\n",
    "4 1 2 4 3\n....\n",
    "5 1 3 2 5\n..#..\n".replace("..#..", "....."),
    "8 1 2 7 8\n..##....\n",
    "200 1 2 200 199\n" + "." * 200 + "\n",
    "200 1 5 199 200\n" + ("..#" * 67)[:200].replace("#", ".", 2)[:0] + "....." + ("#." * 98)[:193] + "..\n",
]


def _check(e):
    return e


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=4, max_value=200))
    pos = sorted(draw(st.lists(st.integers(min_value=1, max_value=n),
                               min_size=4, max_size=4, unique=True)))
    a, p, q, r = pos
    choice = draw(st.integers(min_value=0, max_value=2))
    if choice == 0:
        b, d, c = p, q, r
    elif choice == 1:
        b, d, c = p, r, q
    else:
        b, d, c = q, r, p
    prob = draw(st.sampled_from([0, 1, 3, 5]))
    rocks = draw(st.lists(st.integers(min_value=0, max_value=9),
                          min_size=n, max_size=n))
    s = []
    fixed = {a, b, c, d}
    for i in range(1, n + 1):
        if i in fixed:
            s.append(".")
        else:
            s.append("#" if rocks[i - 1] < prob else ".")
    return "%d %d %d %d %d\n%s\n" % (n, a, b, c, d, "".join(s))


def inputs():
    return _gen()

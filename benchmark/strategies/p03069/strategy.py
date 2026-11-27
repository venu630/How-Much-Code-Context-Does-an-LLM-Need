# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n#.#\n",
    "5\n#.##.\n",
    "9\n.........\n",
    "1\n.\n",
    "1\n#\n",
    "2\n#.\n",
    "2\n.#\n",
    "6\n######\n",
    "10\n#.#.#.#.#.\n",
    "200\n" + ("#." * 100) + "\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    n = draw(st.integers(1, 200))
    if mode == 0:
        s = "".join(draw(st.lists(st.sampled_from(".#"), min_size=n, max_size=n)))
    elif mode == 1:
        k = draw(st.integers(0, n))
        s = "." * k + "#" * (n - k)
    elif mode == 2:
        k = draw(st.integers(0, n))
        s = "#" * k + "." * (n - k)
    else:
        blocks = draw(st.lists(st.tuples(st.sampled_from(".#"), st.integers(1, 20)), min_size=1, max_size=15))
        s = "".join(c * r for c, r in blocks)[:200]
    return "%d\n%s\n" % (len(s), s)


def inputs():
    return _gen()

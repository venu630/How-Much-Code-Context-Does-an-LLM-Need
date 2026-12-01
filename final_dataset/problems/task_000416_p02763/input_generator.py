import string
from hypothesis import strategies as st

EXAMPLES = [
    "7\nabcdbbd\n6\n2 3 6\n1 5 z\n2 1 1\n1 4 a\n1 7 d\n2 1 7\n",
    "1\na\n1\n2 1 1\n",
    "1\na\n3\n1 1 b\n1 1 b\n2 1 1\n",
    "5\naaaaa\n5\n2 1 5\n1 3 b\n2 2 4\n1 3 a\n2 1 5\n",
    "26\nabcdefghijklmnopqrstuvwxyz\n4\n2 1 26\n1 1 z\n2 1 26\n2 26 26\n",
    "10\nabababab ab\n1\n2 1 10\n".replace(" ", ""),
    "200\n" + "a" * 200 + "\n6\n1 100 b\n1 50 b\n1 150 b\n2 1 200\n1 100 a\n2 99 101\n",
    "12\nzzzzyyyyxxxx\n7\n1 1 z\n1 5 z\n1 12 z\n2 1 12\n1 12 x\n2 4 9\n2 12 12\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    k = draw(st.sampled_from([1, 2, 3, 5, 26]))
    alpha = string.ascii_lowercase[:k] if draw(st.booleans()) else draw(
        st.sampled_from(["az", "abc", "xyz", string.ascii_lowercase]))
    s = "".join(draw(st.lists(st.sampled_from(alpha), min_size=n, max_size=n)))
    q = draw(st.integers(min_value=1, max_value=200))
    queries = []
    has2 = False
    for _ in range(q):
        t = draw(st.integers(min_value=1, max_value=2))
        if t == 1:
            i = draw(st.integers(min_value=1, max_value=n))
            c = draw(st.sampled_from(alpha))
            queries.append("1 %d %s" % (i, c))
        else:
            l = draw(st.integers(min_value=1, max_value=n))
            r = draw(st.integers(min_value=l, max_value=n))
            queries.append("2 %d %d" % (l, r))
            has2 = True
    if not has2:
        l = draw(st.integers(min_value=1, max_value=n))
        r = draw(st.integers(min_value=l, max_value=n))
        queries.append("2 %d %d" % (l, r))
    return "%d\n%s\n%d\n%s\n" % (n, s, len(queries), "\n".join(queries))


def inputs():
    return _gen()

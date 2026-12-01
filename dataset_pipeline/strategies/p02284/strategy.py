import hypothesis.strategies as st

LO = -2000000000
HI = 2000000000

SAMPLE = """10
insert 30
insert 88
insert 12
insert 1
insert 20
find 12
insert 17
insert 25
find 16
print
"""

EXAMPLES = [
    SAMPLE,
    "1\ninsert 5\n",
    "2\ninsert -2000000000\nfind -2000000000\n",
    "2\ninsert 2000000000\nfind -2000000000\n",
    "3\ninsert 0\nprint\nfind 1\n",
    "6\ninsert 3\ninsert 1\ninsert 2\nfind 2\nfind 4\nprint\n",
    "12\ninsert 1\ninsert 2\ninsert 3\ninsert 4\ninsert 5\nfind 5\nfind 0\nprint\ninsert -1\nfind -1\nprint\nfind 6\n",
    "8\ninsert 10\ninsert 9\ninsert 8\ninsert 7\nprint\nfind 7\nfind 11\nprint\n",
]


@st.composite
def _gen(draw):
    ni = draw(st.integers(min_value=1, max_value=90))
    small = draw(st.booleans())
    if small:
        kst = st.integers(min_value=-50, max_value=50)
    else:
        kst = st.integers(min_value=LO, max_value=HI)
    keys = draw(st.lists(kst, min_size=1, max_size=ni, unique=True))
    ni = len(keys)
    nf = draw(st.integers(min_value=0, max_value=80))
    npr = draw(st.integers(min_value=0, max_value=10))
    rest = ['i'] * (ni - 1) + ['f'] * nf + ['p'] * npr
    order = draw(st.permutations(rest))
    ops = ['i'] + list(order)
    lines = []
    idx = 0
    inserted = []
    for t in ops:
        if t == 'i':
            k = keys[idx]
            idx += 1
            inserted.append(k)
            lines.append("insert %d" % k)
        elif t == 'f':
            if draw(st.booleans()):
                k = draw(st.sampled_from(inserted))
            else:
                k = draw(kst)
            lines.append("find %d" % k)
        else:
            lines.append("print")
    return "%d\n" % len(lines) + "\n".join(lines) + "\n"


def inputs():
    return _gen()

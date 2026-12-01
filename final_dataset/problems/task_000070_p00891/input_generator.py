import string
from hypothesis import strategies as st

ALPH = string.ascii_uppercase + string.ascii_lowercase + string.digits + "+/"


def encode(bits, pad):
    b = list(bits)
    while len(b) % 6:
        b.append(pad)
    out = []
    for i in range(0, len(b), 6):
        v = 0
        for x in b[i:i + 6]:
            v = v * 2 + x
        out.append(ALPH[v])
    return "".join(out)


def transform(pat, rot, flip):
    p = len(pat)
    m = [row[:] for row in pat]
    for _ in range(rot):
        m = [[m[p - 1 - j][i] for j in range(p)] for i in range(p)]
    if flip:
        m = [row[::-1] for row in m]
    return m


SAMPLE = """48 3 3
gAY4I4wA
gIIgIIgg
w4IAYAg4
g
g
w
153 3 3
kkkkkkkkkkkkkkkkkkkkkkkkkg
SSSSSSSSSSSSSSSSSSSSSSSSSQ
JJJJJJJJJJJJJJJJJJJJJJJJJI
g
Q
I
1 1 2
A
A
A
384 3 2
ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/
BCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/A
CDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/AB
A
A
0 0 0
"""

EXAMPLES = [
    SAMPLE,
    "1 1 1\nA\nA\n0 0 0\n",
    "1 1 1\n/\ng\n0 0 0\n",
    "6 2 1\n+\n9\n/\n0 0 0\n",
    "100 20 5\n" + "\n".join(["/" * 17] * 20) + "\n" + "\n".join(["+"] * 5) + "\n0 0 0\n",
    "12 3 3\nzZ\na0\n+/\nw\ng\n4\n0 0 0\n",
    "7 7 7\n" + "\n".join(["Az", "9+", "/a", "Zz", "05", "+B", "ab"]) + "\n" + "\n".join(["Az", "9+", "/a", "Zz", "05", "+B", "ab"]) + "\n0 0 0\n",
    "5 3 4\nAA\nBB\nCC\n/\n/\n/\n/\n0 0 0\n",
]


@st.composite
def dataset(draw):
    w = draw(st.integers(1, 60))
    h = draw(st.integers(1, 30))
    p = draw(st.integers(1, 12))
    mode = draw(st.sampled_from(["uniform", "sparse", "dense", "const"]))
    if mode == "uniform":
        cell = st.integers(0, 1)
    elif mode == "sparse":
        cell = st.sampled_from([0, 0, 0, 0, 1])
    elif mode == "dense":
        cell = st.sampled_from([1, 1, 1, 1, 0])
    else:
        c = draw(st.integers(0, 1))
        cell = st.just(c)
    img = [draw(st.lists(cell, min_size=w, max_size=w)) for _ in range(h)]
    if p <= w and p <= h and draw(st.booleans()):
        y = draw(st.integers(0, h - p))
        x = draw(st.integers(0, w - p))
        pat = [img[y + i][x:x + p] for i in range(p)]
        pat = transform(pat, draw(st.integers(0, 3)), draw(st.booleans()))
    else:
        pat = [draw(st.lists(cell, min_size=p, max_size=p)) for _ in range(p)]
    lines = ["%d %d %d" % (w, h, p)]
    for row in img:
        lines.append(encode(row, draw(st.integers(0, 1))))
    for row in pat:
        lines.append(encode(row, draw(st.integers(0, 1))))
    return "\n".join(lines)


@st.composite
def _inputs(draw):
    ds = draw(st.lists(dataset(), min_size=1, max_size=3))
    return "\n".join(ds) + "\n0 0 0\n"


def inputs():
    return _inputs()

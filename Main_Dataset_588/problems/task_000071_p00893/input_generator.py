import math
import string
import itertools
from hypothesis import strategies as st

SAMPLE = """1
A=[1 2 3;4 5 6].
1
A=[[1 2 3;4 5 6] [7 8;9 10] [11;12];13 14 15 16 17 18].
3
B=[3 -2 1;-9 8 7].
C=([1 2 3;4 5 6]+B)(2,3).
D=([1 2 3;4 5 6]+B)([1 2],[2 3]).
5
A=2*[1 2;-3 4]'.
B=A([2 1 2],[2 1]).
A=[1 2;3 4]*3.
A=[2]*[1 2;3 4].
A=[1 2;3 4]*[3].
2
A=[11 12 13;0 22 23;0 0 33].
A=[A A';--A''' A].
2
A=[1 -1 1;1 1 -1;-1 1 1]*3.
A=[A -A+-A;-A'([3 2 1],[3 2 1]) -A'].
1
A=1([1 1 1],[1 1 1 1]).
3
A=[1 2 -3;4 -5 6;-7 8 9].
B=A([3 1 2],[2 1 3]).
C=A*B-B*A+-A*-B-B*-A.
3
A=[1 2 3 4 5].
B=A'*A.
C=B([1 5],[5 1]).
3
A=[-11 12 13;21 -22 23;31 32 -33].
B=[1 0 0;0 1 0;0 0 1].
C=[(A-B) (A+B)*B (A+B)*(B-A)([1 1 1],[3 2 1]) [1 2 3;2 1 1;-1 2 1]*(A-B)].
3
A=[11 12 13;0 22 23;0 0 33].
B=[1 2].
C=------A((((B))),B)(B,B)''''''.
2
A=1+[2]+[[3]]+[[[4]]]+2*[[[[5]]]]*3.
B=[(-[([(-A)]+-A)])].
8
A=[1 2;3 4].
B=[A A+[1 1;0 1]*4;A+[1 1;0 1]'*8 A+[1 1;0 1]''*12].
C=B([1],[1]).
C=B([1],[1 2 3 4]).
C=B([1 2 3 4],[1]).
C=B([2 3],[2 3]).
A=[1 2;1 2].
D=(A*-A+-A)'(A'(1,[1 2]),A'(2,[1 2])).
0
"""

EXAMPLES = [
    SAMPLE,
    "1\nA=[5].\n0\n",
    "1\nA=7.\n0\n",
    "2\nA=[1 2;3 4].\nB=[A A;A' -A].\n0\n",
    "1\nA=[32767 0;1 32767]*[2 3;4 5].\n0\n",
    "3\nA=[[1;2] [3 4;5 6];[7 8 9]].\nB=A'*A.\nC=B([3 2 1],[1 1]).\n0\n",
    "1\nA=[[[[1]]]].\n0\n",
    "2\nA=[1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20].\nB=A'*A.\n1\nC=[1;2;3]*[4 5 6].\n0\n",
]


def _num(draw):
    return str(draw(st.one_of(st.integers(0, 20), st.integers(0, 32767))))


def _simple(draw, p, q):
    rows = []
    for _ in range(p):
        rows.append(" ".join(str(draw(st.integers(0, 9))) for _ in range(q)))
    return "[" + ";".join(rows) + "]"


def _split(draw, n):
    sizes = []
    rem = n
    while rem > 0:
        s = draw(st.integers(1, rem))
        sizes.append(s)
        rem -= s
    return sizes


def _wrap(r):
    s, at = r
    return s if at else "(" + s + ")"


def _idx(draw, k, mx):
    vals = [draw(st.integers(1, mx)) for _ in range(k)]
    if k == 1 and draw(st.booleans()):
        return str(vals[0])
    return "[" + " ".join(map(str, vals)) + "]"


def _gen(draw, p, q, depth, vars_):
    r = _gen0(draw, p, q, depth, vars_)
    if len(r[0]) > 60:
        return (_simple(draw, p, q), True)
    return r


def _gen0(draw, p, q, depth, vars_):
    matching = [v for v, sh in vars_.items() if sh == (p, q)]
    if depth <= 0:
        opts = ["simple"]
        if matching:
            opts.append("var")
        if p == 1 and q == 1:
            opts.append("num")
        o = draw(st.sampled_from(opts))
        if o == "var":
            return (draw(st.sampled_from(matching)), True)
        if o == "num":
            return (_num(draw), True)
        return (_simple(draw, p, q), True)
    opts = ["lit", "lit", "lit", "simple", "neg", "add", "mul", "trans", "index", "paren"]
    if matching:
        opts += ["var", "var"]
    if p == 1 and q == 1:
        opts.append("num")
    o = draw(st.sampled_from(opts))
    d = depth - 1
    if o == "var":
        return (draw(st.sampled_from(matching)), True)
    if o == "num":
        return (_num(draw), True)
    if o == "simple":
        return (_simple(draw, p, q), True)
    if o == "lit":
        rows = []
        for h in _split(draw, p):
            elems = []
            for c in _split(draw, q):
                elems.append(_gen(draw, h, c, d, vars_)[0])
            rows.append(" ".join(elems))
        return ("[" + ";".join(rows) + "]", True)
    if o == "neg":
        return ("-" + _wrap(_gen(draw, p, q, d, vars_)), False)
    if o == "add":
        a = _gen(draw, p, q, d, vars_)[0]
        b = _gen(draw, p, q, d, vars_)[0]
        op = draw(st.sampled_from("+-"))
        return (a + op + b, False)
    if o == "mul":
        if draw(st.booleans()):
            a = _wrap(_gen(draw, 1, 1, d, vars_))
            b = _wrap(_gen(draw, p, q, d, vars_))
            if draw(st.booleans()):
                a, b = b, a
            return (a + "*" + b, False)
        k = draw(st.integers(1, 4))
        a = _wrap(_gen(draw, p, k, d, vars_))
        b = _wrap(_gen(draw, k, q, d, vars_))
        return (a + "*" + b, False)
    if o == "trans":
        t = draw(st.integers(1, 3))
        if t % 2 == 1:
            inner = _wrap(_gen(draw, q, p, d, vars_))
        else:
            inner = _wrap(_gen(draw, p, q, d, vars_))
        return (inner + "'" * t, True)
    if o == "index":
        P = draw(st.integers(1, 4))
        Q = draw(st.integers(1, 4))
        inner = _wrap(_gen(draw, P, Q, d, vars_))
        return (inner + "(" + _idx(draw, p, P) + "," + _idx(draw, q, Q) + ")", True)
    # paren
    return ("(" + _gen(draw, p, q, d, vars_)[0] + ")", True)


@st.composite
def _dataset(draw):
    n = draw(st.integers(1, 10))
    vars_ = {}
    lines = []
    for _ in range(n):
        name = draw(st.sampled_from("ABCDE"))
        p = draw(st.integers(1, 4))
        q = draw(st.integers(1, 4))
        depth = draw(st.integers(0, 3))
        s = _gen(draw, p, q, depth, vars_)[0]
        if len(s) > 76:
            s = _simple(draw, p, q)
        lines.append(name + "=" + s + ".")
        vars_[name] = (p, q)
    return str(n) + "\n" + "\n".join(lines) + "\n"


@st.composite
def _inputs(draw):
    k = draw(st.integers(1, 3))
    parts = [draw(_dataset()) for _ in range(k)]
    return "".join(parts) + "0\n"


def inputs():
    return _inputs()

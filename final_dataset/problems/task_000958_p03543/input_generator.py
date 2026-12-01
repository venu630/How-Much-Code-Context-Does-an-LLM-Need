from hypothesis import strategies as st

EXAMPLES = [
    "2 2 1 1 2\nR0 10 0\nR1 5 1\nC0 R0SE R1SE\nC1 R1SE R0ES\nP0SE R0 4\nD0 x y\n0 R0SE-S R1SE-E\n0 P0SE R0ES-S\n",
    "1 0 0 0 1\nR0 1 1\n0 R0SE-S R0SE-E\n",
    "1 0 0 0 1\nR0 3 0\n1 a b\n",
    "1 0 0 0 1\nR0 3 1\n0 R0SE-E R0SE-S\n",
    "1 0 0 0 1\nR0 3 0\n0 R0ES-E R0ES-E\n",
    "1 1 2 0 2\nR0 10 0\nC0 R0SE R0ES\nP0ES R0 3\nP1SE R0 10\n0 R0SE-S P0ES\n0 P1SE R0ES-S\n",
    "3 3 2 0 3\nR0 7 1\nR1 4 0\nR2 9 1\nC0 R0SE R1SE\nC1 R1SE R2SE\nC2 R2SE R1ES\nP0SE R2 5\nP1ES R1 0\n0 R0SE-S R1ES-S\n0 R0SE-S P0SE\n1 x y\n",
]


@st.composite
def _gen(draw):
    L = draw(st.integers(min_value=1, max_value=8))
    roads = []
    directed = []
    nodes = []
    for i in range(L):
        length = draw(st.integers(min_value=1, max_value=100))
        flag = draw(st.integers(min_value=0, max_value=1))
        name = "R%d" % i
        roads.append((name, length, flag))
        directed.append(name + "SE")
        nodes.append(name + "SE-S")
        nodes.append(name + "SE-E")
        if flag == 0:
            directed.append(name + "ES")
            nodes.append(name + "ES-E")
            nodes.append(name + "ES-S")
    C = draw(st.integers(min_value=0, max_value=15))
    crossings = []
    for j in range(C):
        a = draw(st.sampled_from(directed))
        b = draw(st.sampled_from(directed))
        crossings.append("C%d %s %s" % (j, a, b))
    P = draw(st.integers(min_value=0, max_value=10))
    parkings = []
    for j in range(P):
        ri = draw(st.integers(min_value=0, max_value=L - 1))
        name, length, flag = roads[ri]
        d = draw(st.sampled_from(["SE", "ES"]))
        dist = draw(st.integers(min_value=0, max_value=length))
        pname = "P%d%s" % (j, d)
        parkings.append("%s %s %d" % (pname, name, dist))
        if d == "SE" or flag == 0:
            nodes.append(pname)
    D = draw(st.integers(min_value=0, max_value=3))
    deliveries = ["D%d a b" % j for j in range(D)]
    Q = draw(st.integers(min_value=1, max_value=10))
    queries = []
    for j in range(Q):
        t = draw(st.sampled_from([0, 0, 0, 1]))
        if t == 0:
            s = draw(st.sampled_from(nodes))
            e = draw(st.sampled_from(nodes))
            queries.append("0 %s %s" % (s, e))
        else:
            queries.append("1 x y")
    lines = ["%d %d %d %d %d" % (L, C, P, D, Q)]
    lines += ["%s %d %d" % r for r in roads]
    lines += crossings + parkings + deliveries + queries
    return "\n".join(lines) + "\n"


def inputs():
    return st.one_of(_gen(), st.sampled_from(EXAMPLES))

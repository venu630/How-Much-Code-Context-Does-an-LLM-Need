# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, s, edges):
    lines = [f"{n} {len(edges)}", s]
    lines += [f"{a} {b}" for a, b in edges]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "2 3\nAB\n1 1\n1 2\n2 2\n",
    "4 3\nABAB\n1 2\n2 3\n3 1\n",
    "13 23\nABAAAABBBBAAB\n7 1\n10 6\n1 11\n2 10\n2 8\n2 11\n11 12\n8 3\n7 12\n11 2\n13 13\n11 9\n4 1\n9 7\n9 6\n8 13\n8 6\n4 10\n8 7\n4 3\n2 1\n8 12\n6 9\n",
    "13 17\nBBABBBAABABBA\n7 1\n7 9\n11 12\n3 9\n11 9\n2 1\n11 5\n12 11\n10 8\n1 11\n1 8\n7 7\n9 10\n8 8\n8 12\n6 2\n13 11\n",
    "2 1\nAA\n1 2\n",
    "2 1\nAB\n1 1\n",
    "3 4\nAAB\n1 1\n3 3\n1 3\n2 3\n",
    "4 4\nAABB\n1 2\n3 4\n1 3\n2 4\n",
    "5 5\nABABA\n1 2\n2 3\n3 4\n4 5\n5 1\n",
    "2 2\nAB\n1 2\n1 2\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=30))
    mode = draw(st.sampled_from(["rand", "rand", "allA", "allB", "alt"]))
    if mode == "rand":
        s = "".join(draw(st.lists(st.sampled_from("AB"), min_size=n, max_size=n)))
    elif mode == "allA":
        s = "A" * n
    elif mode == "allB":
        s = "B" * n
    else:
        s = "".join("AB"[i % 2] for i in range(n))
    m = draw(st.integers(min_value=1, max_value=60))
    node = st.integers(min_value=1, max_value=n)
    edges = []
    for _ in range(m):
        kind = draw(st.integers(min_value=0, max_value=4))
        if kind == 0:
            v = draw(node)
            edges.append((v, v))
        elif kind == 1 and edges:
            e = draw(st.sampled_from(edges))
            edges.append(e)
        else:
            a = draw(node)
            b = draw(node)
            edges.append((a, b))
    return _fmt(n, s, edges)


def inputs():
    return _gen()

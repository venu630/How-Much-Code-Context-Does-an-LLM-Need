# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, parents):
    # parents: dict node -> parent for nodes 2..n
    return str(n) + "\n" + "".join(str(parents[i]) + "\n" for i in range(2, n + 1))


@st.composite
def _tree(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    order = [1] + draw(st.permutations(list(range(2, n + 1))))
    mode = draw(st.sampled_from(["random", "chain", "star", "recent", "caterpillar"]))
    parents = {}
    for k in range(1, n):
        if mode == "chain":
            j = k - 1
        elif mode == "star":
            j = 0
        elif mode == "recent":
            lo = max(0, k - 3)
            j = draw(st.integers(min_value=lo, max_value=k - 1))
        elif mode == "caterpillar":
            if draw(st.booleans()):
                j = k - 1
            else:
                j = draw(st.integers(min_value=0, max_value=k - 1))
        else:
            j = draw(st.integers(min_value=0, max_value=k - 1))
        parents[order[k]] = order[j]
    return _fmt(n, parents)


def inputs():
    return _tree()


EXAMPLES = [
    "5\n1\n1\n2\n4\n",
    "7\n1\n2\n1\n3\n1\n4\n",
    "4\n4\n4\n1\n",
    "2\n1\n",
    "3\n3\n1\n",
    "200\n" + "".join("1\n" for _ in range(199)),
    "200\n" + "".join(str(i - 1) + "\n" for i in range(2, 201)),
    "150\n" + "".join(str(i // 2) + "\n" for i in range(2, 151)),
]

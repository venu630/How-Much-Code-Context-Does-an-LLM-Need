# MASK_UNREACHABLE
import itertools
from hypothesis import strategies as st


def _is_tree(edges):
    parent = list(range(5))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    for a, b in edges:
        ra, rb = find(a), find(b)
        if ra == rb:
            return False
        parent[ra] = rb
    return True


def _all_trees():
    all_edges = list(itertools.combinations(range(1, 5), 2))
    return [list(c) for c in itertools.combinations(all_edges, 3) if _is_tree(c)]


@st.composite
def _gen(draw):
    trees = _all_trees()
    tree = draw(st.sampled_from(trees))
    perm = draw(st.permutations(tree))
    lines = []
    for a, b in perm:
        if draw(st.booleans()):
            a, b = b, a
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()


EXAMPLES = [
    "4 2\n1 3\n2 3\n",
    "3 2\n2 4\n1 2\n",
    "2 1\n3 2\n4 3\n",
    "1 2\n1 3\n1 4\n",
    "4 1\n4 2\n4 3\n",
    "1 2\n2 3\n3 4\n",
    "1 4\n4 3\n3 2\n",
    "3 1\n3 4\n2 3\n",
]

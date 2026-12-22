# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "8\nwood 3000\nstring 800\nrice 36\nwater 0\nracket 5000\nmicrophone 9800\nonigiri 140\nguitar 98000\n3\nracket 2 wood string\nonigiri 2 rice water\nguitar 3 racket microphone onigiri\nguitar\n1\ncomputer 300000\n0\ncomputer\n0\n",
    "1\na 0\n0\na\n0\n",
    "1\n" + "Z" * 100 + " 1000000\n0\n" + "Z" * 100 + "\n0\n",
    "3\na 5\nb 7\nc 100\n1\nc 3 a a b\nc\n0\n",
    "4\nx 1000000\ny 1000000\nz 1000000\nw 1\n3\ny 1 w\nz 2 y y\nx 2 z z\nx\n0\n",
    "3\nA 10\nB 20\nC 5\n2\nC 2 A B\nB 1 A\nA\n0\n",
    "2\np 0\nq 0\n1\nq 1 p\nq\n2\np 3\nq 1\n1\nq 1 p\nq\n0\n",
]


@st.composite
def _dataset(draw):
    n = draw(st.one_of(st.integers(1, 12), st.integers(1, 100)))
    names = draw(st.lists(
        st.text(alphabet=string.ascii_letters, min_size=1,
                max_size=draw(st.sampled_from([3, 8, 100]))),
        min_size=n, max_size=n, unique=True))
    prices = draw(st.lists(
        st.one_of(st.integers(0, 1000000), st.integers(0, 100), st.sampled_from([0, 1000000])),
        min_size=n, max_size=n))
    # recipes: item at index i uses only items with index < i (DAG)
    recipe_lines = []
    candidates = list(range(1, n))
    if candidates:
        has = draw(st.lists(st.sampled_from(candidates), unique=True,
                            max_size=min(len(candidates), 100)))
    else:
        has = []
    budget = 15000 // 30
    for i in has:
        maxk = min(10, 100) if n <= 30 else 4
        k = draw(st.integers(1, maxk))
        ing = draw(st.lists(st.integers(0, i - 1), min_size=k, max_size=k))
        recipe_lines.append(names[i] + " " + str(k) + " " + " ".join(names[j] for j in ing))
    if recipe_lines:
        recipe_lines = draw(st.permutations(recipe_lines))
    item_lines = [names[i] + " " + str(prices[i]) for i in range(n)]
    item_lines = draw(st.permutations(item_lines))
    if has and draw(st.booleans()):
        target = names[draw(st.sampled_from(has))]
    else:
        target = names[draw(st.integers(0, n - 1))]
    out = [str(n)] + list(item_lines) + [str(len(recipe_lines))] + list(recipe_lines) + [target]
    return "\n".join(out) + "\n"


@st.composite
def _all(draw):
    d = draw(st.integers(1, 3))
    parts = [draw(_dataset()) for _ in range(d)]
    return "".join(parts) + "0\n"


def inputs():
    return _all()

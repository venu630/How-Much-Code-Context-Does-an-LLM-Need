# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10**9

EXAMPLES = [
    "3\n4 7\n2 9\n6 2\n",
    "5\n1 10\n3 6\n5 2\n4 4\n2 8\n",
    "2\n1 1000000000\n1000000000 1\n",
    "1\n1 0\n",
    "1\n1000000000 1000000000\n",
    "1\n1000000000 0\n",
    "3\n1 2\n2 1\n3 0\n",
    "2\n5 0\n1 1000000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    small = draw(st.booleans())
    hi = draw(st.sampled_from([max(n, 10), max(n, 300), MAXV])) if small else MAXV
    A = draw(st.lists(st.integers(min_value=1, max_value=hi), min_size=n, max_size=n, unique=True))
    A.sort()
    span = A[-1] - A[0]
    budget = MAXV - span  # >= 1
    mode = draw(st.sampled_from(["zero", "small", "any", "max"]))
    if mode == "zero":
        blast = 0
    elif mode == "max":
        blast = budget
    elif mode == "small":
        blast = draw(st.integers(min_value=0, max_value=min(budget, 10)))
    else:
        blast = draw(st.integers(min_value=0, max_value=budget))
    remaining = budget - blast
    B = [0] * n
    B[-1] = blast
    emax = draw(st.sampled_from([0, 3, 1000, MAXV]))
    for i in range(n - 2, -1, -1):
        e = draw(st.integers(min_value=0, max_value=emax))
        e = min(e, remaining)
        remaining -= e
        B[i] = B[i + 1] + (A[i + 1] - A[i]) + e
    pairs = list(zip(A, B))
    pairs = draw(st.permutations(pairs))
    lines = [str(n)] + ["%d %d" % (a, b) for a, b in pairs]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()

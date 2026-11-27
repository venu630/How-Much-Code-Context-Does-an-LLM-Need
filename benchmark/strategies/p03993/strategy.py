# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4\n2 1 4 3\n",
    "3\n2 3 1\n",
    "5\n5 5 5 5 1\n",
    "2\n2 1\n",
    "6\n2 1 4 3 6 5\n",
    "5\n2 3 4 5 1\n",
    "200\n" + " ".join(str(i + 2 if i % 2 == 0 else i) for i in range(200)) + "\n",
    "200\n" + " ".join(str(1 if i != 0 else 2) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    a = [0] * n
    for i in range(n):
        v = draw(st.integers(min_value=1, max_value=n - 1))
        if v >= i + 1:
            v += 1
        a[i] = v
    k = draw(st.integers(min_value=0, max_value=n // 2))
    for _ in range(k):
        i = draw(st.integers(min_value=0, max_value=n - 1))
        j = draw(st.integers(min_value=0, max_value=n - 1))
        if i != j:
            a[i] = j + 1
            a[j] = i + 1
    return f"{n}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()

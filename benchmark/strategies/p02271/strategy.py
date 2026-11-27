# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5\n1 5 7 10 21\n8\n2 4 17 8 22 21 100 35\n",
    "2\n1 1\n2\n1 2\n",
    "2\n2000 2000\n3\n2000 1 1999\n",
    "3\n1 2 3\n6\n1 2 3 4 5 6\n",
    "14\n" + " ".join(str(i * 100 + 1) for i in range(1, 15)) + "\n10\n1 101 201 2000 1999 1000 500 302 1500 7\n",
    "12\n" + " ".join(["1"] * 12) + "\n13\n" + " ".join(str(i) for i in range(1, 14)) + "\n",
    "4\n2000 1 1000 999\n5\n2000 1999 1 3000 1000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=14))
    small = draw(st.booleans())
    hi = draw(st.sampled_from([10, 50, 2000])) if small else 2000
    A = draw(st.lists(st.integers(min_value=1, max_value=hi), min_size=n, max_size=n))
    q = draw(st.integers(min_value=2, max_value=200))
    Ms = []
    for _ in range(q):
        if draw(st.booleans()):
            # sum of a random subset, clamped into range
            mask = draw(st.lists(st.booleans(), min_size=n, max_size=n))
            s = sum(a for a, b in zip(A, mask) if b)
            if 1 <= s <= 2000:
                Ms.append(s)
                continue
        Ms.append(draw(st.integers(min_value=1, max_value=2000)))
    return f"{n}\n{' '.join(map(str, A))}\n{q}\n{' '.join(map(str, Ms))}\n"


def inputs():
    return _gen()

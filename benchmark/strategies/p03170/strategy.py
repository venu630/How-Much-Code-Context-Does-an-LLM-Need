# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 4\n2 3\n",
    "2 5\n2 3\n",
    "2 7\n2 3\n",
    "3 20\n1 2 3\n",
    "3 21\n1 2 3\n",
    "1 100000\n1\n",
    "1 1\n1\n",
    "1 5\n5\n",
    "100 1000\n" + " ".join(str(i * 10) for i in range(1, 101)) + "\n",
    "5 99999\n2 7 13 1000 99999\n",
]


@st.composite
def _gen(draw):
    K = draw(st.one_of(st.integers(1, 20), st.integers(1, 2000), st.integers(1, 20000)))
    nmax = min(100, K)
    N = draw(st.integers(1, min(nmax, draw(st.sampled_from([3, 10, 100])))))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        hi = min(K, 50)
        if hi < N:
            hi = K
    else:
        hi = K
    A = draw(st.lists(st.integers(1, hi), min_size=N, max_size=N, unique=True))
    A.sort()
    return f"{N} {K}\n" + " ".join(map(str, A)) + "\n"


def inputs():
    return _gen()

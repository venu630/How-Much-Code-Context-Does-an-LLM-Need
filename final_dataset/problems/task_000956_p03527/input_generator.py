import string
from hypothesis import strategies as st

EXAMPLES = [
    "bixzja\n2\n2 3\n3 6\n",
    "abc\n1\n2 2\n",
    "cassert\n4\n1 2\n3 4\n1 1\n2 2\n",
    "a\n1\n1 1\n",
    "ab\n1\n1 2\n",
    "ab\n2\n1 1\n2 2\n",
    "abcde\n4\n3 3\n3 5\n1 3\n4 5\n",
    "abcdef\n3\n1 6\n2 4\n4 6\n",
    "zz\n1\n1 1\n",
    "abcdefghijklmnopqrstuvwxyz\n5\n1 13\n14 26\n5 20\n1 1\n26 26\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=2))
    letters = string.ascii_lowercase
    if mode == 0:
        S = draw(st.text(alphabet=letters, min_size=n, max_size=n))
    else:
        half = draw(st.text(alphabet=letters, min_size=(n + 1) // 2, max_size=(n + 1) // 2))
        arr = list(half) + list(reversed(half[: n // 2]))
        arr = arr[:n]
        changes = draw(st.integers(min_value=0, max_value=3 if mode == 1 else 0))
        for _ in range(changes):
            p = draw(st.integers(min_value=0, max_value=n - 1))
            arr[p] = draw(st.sampled_from(letters))
        S = "".join(arr)
    N = draw(st.integers(min_value=1, max_value=200))
    k = n // 2
    ops = []
    for _ in range(N):
        t = draw(st.integers(min_value=0, max_value=5))
        if t == 0 or n == 1:
            l = draw(st.integers(min_value=1, max_value=n))
            r = draw(st.integers(min_value=l, max_value=n))
        elif t == 1:
            # symmetric
            l = draw(st.integers(min_value=1, max_value=(n + 1) // 2))
            r = n + 1 - l
        elif t == 2 and k >= 1:
            # left half
            l = draw(st.integers(min_value=1, max_value=k))
            r = draw(st.integers(min_value=l, max_value=k))
        elif t == 3 and k >= 1:
            # right half
            lo = n - k + 1
            l = draw(st.integers(min_value=lo, max_value=n))
            r = draw(st.integers(min_value=l, max_value=n))
        elif t == 4:
            # touching middle
            mid = k + 1
            if draw(st.booleans()):
                l = draw(st.integers(min_value=1, max_value=mid))
                r = mid
            else:
                l = mid
                r = draw(st.integers(min_value=mid, max_value=n))
        else:
            l = draw(st.integers(min_value=1, max_value=max(1, k)))
            r = draw(st.integers(min_value=max(l, n - k), max_value=n))
        ops.append(f"{l} {r}")
    return S + "\n" + str(N) + "\n" + "\n".join(ops) + "\n"


def inputs():
    return _gen()

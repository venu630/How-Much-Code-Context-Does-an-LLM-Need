import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "4 3\n3 3 -4 -2\n",
    "10 40\n5 4 3 2 -1 0 0 0 0 0\n",
    "30 413\n-170202098 -268409015 537203564 983211703 21608710 -443999067 -937727165 -97596546 -372334013 398994917 -972141167 798607104 -949068442 -959948616 37909651 0 886627544 -20098238 0 -948955241 0 -214720580 277222296 -18897162 834475626 0 -425610555 110117526 663621752 0\n",
    "2 1\n-1000000000 1000000000\n",
    "3 2\n-1000000000 1 1000000000\n",
    "4 4\n-5 -5 5 5\n",
    "6 5\n-1 -2 -3 4 5 6\n",
    "5 10\n-1000000000 -1000000000 0 1000000000 1000000000\n",
    "2 1\n0 0\n",
    "8 28\n1 2 3 4 5 6 7 8\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=150))
    mode = draw(st.sampled_from(["small", "tiny", "big", "mixed"]))
    if mode == "tiny":
        val = st.integers(min_value=-3, max_value=3)
    elif mode == "small":
        val = st.integers(min_value=-20, max_value=20)
    elif mode == "big":
        val = st.integers(min_value=-10**9, max_value=10**9)
    else:
        val = st.one_of(
            st.integers(min_value=-10**9, max_value=10**9),
            st.sampled_from([-10**9, 10**9, 0, 1, -1]),
            st.integers(min_value=-10, max_value=10),
        )
    a = draw(st.lists(val, min_size=n, max_size=n))
    force = draw(st.booleans())
    if force or draw(st.integers(0, 3)) > 0:
        # ensure at least one negative and one positive
        neg = draw(st.integers(min_value=1, max_value=10**9 if mode != "tiny" else 3))
        pos = draw(st.integers(min_value=1, max_value=10**9 if mode != "tiny" else 3))
        i = draw(st.integers(0, n - 1))
        j = draw(st.integers(0, n - 1).filter(lambda x: x != i))
        if not any(x < 0 for x in a):
            a[i] = -neg
        if not any(x > 0 for x in a):
            # choose an index that is not the only negative
            negs = [k for k, x in enumerate(a) if x < 0]
            if len(negs) == 1 and negs[0] == j:
                j = i if i != j else (j + 1) % n
            a[j] = pos
    nn = sum(1 for x in a if x < 0)
    pp = sum(1 for x in a if x > 0)
    total = n * (n - 1) // 2
    if nn * pp > 0 and draw(st.integers(0, 3)) > 0:
        k = draw(st.one_of(
            st.integers(min_value=1, max_value=nn * pp),
            st.sampled_from([1, nn * pp]),
        ))
    else:
        k = draw(st.one_of(
            st.integers(min_value=1, max_value=total),
            st.sampled_from([1, total]),
        ))
    return f"{n} {k}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()

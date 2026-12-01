import math
import string
import itertools
from hypothesis import strategies as st

# Note: the reference program divides by zero when (n_i-1)//K == 0 and
# sum(d) % m != 0, so every generated query uses n_i >= K+1.

EXAMPLES = [
    "3 1\n3 1 4\n5 3 2\n",
    "7 3\n27 18 28 18 28 46 1000000000\n1000000000 1 7\n1000000000 2 10\n1000000000 3 12\n",
    "1 1\n1\n2 0 2\n",
    "1 3\n1000000000\n1000000000 1000000000 1000000000\n2 0 999999999\n100 5 3\n",
    "4 2\n0 0 0 0\n5 7 3\n100 0 2\n",
    "5 4\n2 4 6 8 10\n6 1 2\n17 3 5\n123 9 7\n1000 0 13\n",
    "2 2\n3 5\n3 0 8\n50 1 8\n",
    "6 3\n1 2 3 4 5 6\n7 0 1000000000\n500 999999999 1000000000\n77777 12345 97\n",
]


@st.composite
def _gen(draw):
    K = draw(st.integers(min_value=1, max_value=40))
    Q = draw(st.integers(min_value=1, max_value=8))
    dmode = draw(st.sampled_from(["small", "big", "zero", "mixed"]))
    if dmode == "small":
        d = draw(st.lists(st.integers(0, 20), min_size=K, max_size=K))
    elif dmode == "big":
        d = draw(st.lists(st.integers(0, 10**9), min_size=K, max_size=K))
    elif dmode == "zero":
        d = [0] * K
    else:
        d = draw(st.lists(st.one_of(st.integers(0, 20), st.integers(0, 10**9),
                                    st.sampled_from([0, 10**9])),
                          min_size=K, max_size=K))
    lines = [f"{K} {Q}", " ".join(map(str, d))]
    big_used = 0
    for _ in range(Q):
        nmode = draw(st.sampled_from(["tiny", "small", "medium", "big"]))
        if nmode == "big" and big_used >= 2:
            nmode = "medium"
        if nmode == "tiny":
            n = draw(st.integers(K + 1, 3 * K + 3))
        elif nmode == "small":
            n = draw(st.integers(K + 1, K + 1000))
        elif nmode == "medium":
            n = draw(st.integers(K + 1, 10**6))
        else:
            big_used += 1
            n = draw(st.integers(K + 1, 10**9))
        n = max(n, K + 1)
        n = min(n, 10**9)
        x = draw(st.one_of(st.integers(0, 20), st.integers(0, 10**9),
                           st.sampled_from([0, 10**9])))
        m = draw(st.one_of(st.integers(2, 20), st.integers(2, 10**9),
                           st.sampled_from([2, 10**9])))
        lines.append(f"{n} {x} {m}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()

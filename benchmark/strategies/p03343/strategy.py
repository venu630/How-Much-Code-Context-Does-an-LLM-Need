# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 3 2\n4 3 1 5 2\n",
    "10 1 6\n1 1 2 3 5 8 13 21 34 55\n",
    "11 7 5\n24979445 861648772 623690081 433933447 476190629 262703497 211047202 971407775 628894325 731963982 822804784\n",
    "1 1 1\n1\n",
    "1 1 1\n1000000000\n",
    "6 6 1\n5 5 5 5 5 5\n",
    "8 2 7\n1000000000 1 999999999 2 3 1000000000 7 7\n",
    "200 50 151\n" + " ".join(str((i * 7919) % 1000000000 + 1) for i in range(200)) + "\n",
    "200 1 200\n" + " ".join(str(10**9 - i * 3) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        n = draw(st.integers(1, 8))
    elif mode == 1:
        n = draw(st.integers(1, 40))
    else:
        n = draw(st.integers(1, 200))
    k = draw(st.integers(1, n))
    q = draw(st.integers(1, n - k + 1))
    vmode = draw(st.integers(0, 2))
    if vmode == 0:
        vals = st.integers(1, 10)
    elif vmode == 1:
        vals = st.integers(1, 10**9)
    else:
        vals = st.sampled_from([1, 2, 10**9, 10**9 - 1, 500000000])
    a = draw(st.lists(vals, min_size=n, max_size=n))
    return f"{n} {k} {q}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()

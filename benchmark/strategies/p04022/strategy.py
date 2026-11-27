# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10**10

PRIMES = [2, 3, 5, 7, 11, 13, 17, 2129, 2153, 2161, 2203, 46337, 99991, 100003, 1000003, 1000000007]


def _fmt(vals):
    return str(len(vals)) + "\n" + "".join(str(v) + "\n" for v in vals)


EXAMPLES = [
    "8\n1\n2\n3\n4\n5\n6\n7\n8\n",
    "6\n2\n4\n8\n16\n32\n64\n",
    "10\n1\n10\n100\n1000000007\n10000000000\n1000000009\n999999999\n999\n999\n999\n",
    "1\n1\n",
    "1\n10000000000\n",
    "5\n1\n1\n1\n1\n1\n",
    "6\n9998200081\n99991\n10000600009\n100003\n4\n2\n",
    "7\n8\n27\n125\n1000\n2\n4\n16\n",
    "6\n4644864\n2153\n4635409\n2\n3\n18\n",
]


@st.composite
def _structured(draw):
    k = draw(st.integers(0, 4))
    v = 1
    for _ in range(k):
        p = draw(st.sampled_from(PRIMES))
        e = draw(st.integers(1, 5))
        nv = v * p ** e
        if nv <= MAXV:
            v = nv
    return v


@st.composite
def _value(draw):
    c = draw(st.integers(0, 9))
    if c <= 1:
        return draw(st.integers(1, MAXV))
    if c <= 3:
        return draw(st.integers(1, 64))
    return draw(_structured())


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    pool_size = draw(st.integers(1, 30))
    pool = draw(st.lists(_value(), min_size=pool_size, max_size=pool_size))
    vals = []
    for _ in range(n):
        if draw(st.booleans()):
            vals.append(draw(st.sampled_from(pool)))
        else:
            vals.append(draw(_value()))
    return _fmt(vals)


def inputs():
    return _gen()

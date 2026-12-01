# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10**12

EXAMPLES = [
    "12 18\n",
    "420 660\n",
    "1 2019\n",
    "1 1\n",
    "1000000000000 1000000000000\n",
    "999999999989 999999999989\n",
    "614889782588491410 1\n".replace("614889782588491410", "304250263527210"),
    "999999999989 1000000000000\n",
    "549755813888 1\n",
    "963761198400 963761198400\n",
]

SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
BIG_PRIMES = [999999999989, 999999937, 1000003, 999983, 1000000007, 99991]


@st.composite
def _built(draw):
    common = draw(st.lists(st.sampled_from(SMALL_PRIMES), max_size=10))
    def make(extra_list):
        v = 1
        for p in common + extra_list:
            if v * p <= MAXV:
                v *= p
        return v
    ea = draw(st.lists(st.sampled_from(SMALL_PRIMES + BIG_PRIMES), max_size=8))
    eb = draw(st.lists(st.sampled_from(SMALL_PRIMES + BIG_PRIMES), max_size=8))
    return make(ea), make(eb)


@st.composite
def _gen(draw):
    kind = draw(st.integers(0, 3))
    if kind == 0:
        a = draw(st.integers(1, MAXV))
        b = draw(st.integers(1, MAXV))
    elif kind == 1:
        a = draw(st.integers(1, 1000))
        b = draw(st.integers(1, 1000))
    elif kind == 2:
        a, b = draw(_built())
    else:
        a = draw(st.sampled_from([1, MAXV, 999999999989, 2**39, 3**25, 963761198400]))
        b = draw(st.one_of(st.integers(1, MAXV), st.sampled_from([1, MAXV, 999999999989, 2**39])))
    if draw(st.booleans()):
        a, b = b, a
    return f"{a} {b}\n"


def inputs():
    return _gen()

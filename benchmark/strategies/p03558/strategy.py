import hypothesis.strategies as st

EXAMPLES = [
    "6\n",
    "41\n",
    "79992\n",
    "2\n",
    "99999\n",
    "7\n",
    "4\n",
    "3\n",
    "65536\n",
    "97\n",
]

_SMALL_PRIMES = [2, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
                 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 9))
    if mode < 5:
        # single distinct prime factor (not 3) -> reaches region, one heavy loop
        p = draw(st.sampled_from(_SMALL_PRIMES))
        maxe = 1
        while p ** (maxe + 1) <= 100000:
            maxe += 1
        e = draw(st.integers(1, maxe))
        k = p ** e
    else:
        # divisible by 3 -> quick exit
        m = draw(st.integers(1, 33333))
        k = 3 * m
    return "%d\n" % k


def inputs():
    return _gen()

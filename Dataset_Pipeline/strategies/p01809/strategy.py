# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10**9 - 1

EXAMPLES = [
    "1 2\n",
    "21 30\n",
    "1 3\n",
    "1 999999999\n",
    "999999998 999999999\n",
    "1 999999937\n",
    "2 4\n",
    "1 536870912\n",
    "1 223092870\n",
    "7 998001\n",
]


@st.composite
def _pair(draw):
    kind = draw(st.integers(0, 4))
    if kind == 0:
        q = draw(st.integers(2, MAXV))
    elif kind == 1:
        q = draw(st.integers(2, 100))
    elif kind == 2:
        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
        q = 1
        for pr in draw(st.lists(st.sampled_from(primes), min_size=1, max_size=12)):
            if q * pr <= MAXV:
                q *= pr
        if q < 2:
            q = 2
    elif kind == 3:
        q = draw(st.sampled_from([999999937, 999999929, 1000003 * 997, 31607 * 31607,
                                  999983, 65537, 999999999, 536870912]))
    else:
        q = draw(st.integers(2, MAXV))
        # p divides q sometimes
        divs = [d for d in range(1, 50) if q % d == 0 and d < q]
        if divs:
            p = draw(st.sampled_from(divs))
            return p, q
    p = draw(st.integers(1, q - 1))
    return p, q


def inputs():
    return _pair().map(lambda t: f"{t[0]} {t[1]}\n")

# MASK_UNREACHABLE
from hypothesis import strategies as st

LIMIT = 10**9


def _fr(n):
    if n == 0:
        return None
    r = pow(abs(n), 0.2) * n / abs(n)
    return pow(r, 5) == n


def _ok(X):
    res = _fr(X)
    if res is None:
        return False
    if res:
        return True
    for b in range(1, 201):
        res = _fr(X + pow(b, 5))
        if res is None:
            return False
        if res:
            return True
        res = _fr(X - pow(b, 5))
        if res is None:
            return False
        if res:
            return True
    return False


@st.composite
def _pair_x(draw):
    B = draw(st.one_of(
        st.integers(min_value=-63, max_value=119),
        st.integers(min_value=-5, max_value=5),
    ))
    maxd = 0
    d = 1
    while (B + d) ** 5 - B ** 5 <= LIMIT:
        maxd = d
        d += 1
    if maxd == 0:
        B = 0
        maxd = 63
    d = draw(st.one_of(
        st.integers(min_value=1, max_value=maxd),
        st.integers(min_value=1, max_value=min(3, maxd)),
    ))
    A = B + d
    return A ** 5 - B ** 5


def inputs():
    return _pair_x().filter(lambda x: 1 <= x <= LIMIT and _ok(x)).map(lambda x: "%d\n" % x)


EXAMPLES = [
    "33\n",
    "1\n",
    "31\n",
    "32\n",
    "2\n",
    "64\n",
    "1023\n",
    "1025\n",
    "33554433\n",
    "33554431\n",
]

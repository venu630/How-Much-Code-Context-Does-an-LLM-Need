from hypothesis import strategies as st

LIM = 10**18

EXAMPLES = [
    "5 3 4 10007\n",
    "4 8 1 1000000\n",
    "107 10000000000007 1000000000000007 998244353\n",
    "1 1 1 2\n",
    "999999999999999999 1 1 1000000000\n",
    "1 999999999999999999 999999999999999999 999999937\n",
    "2 9 1 1000000000\n",
    "10 1 111111111111111110 123456789\n",
    "2 99999999999999999 900000000000000000 2\n",
    "1000 999999999999 999999999 1000000007\n",
]


def _num_with_digits(d):
    lo = 10 ** (d - 1)
    hi = 10 ** d - 1
    return st.one_of(
        st.integers(min_value=lo, max_value=hi),
        st.sampled_from([lo, hi, lo + 1, hi - 1 if hi - 1 >= lo else lo]),
    )


@st.composite
def _case(draw):
    da = draw(st.integers(min_value=1, max_value=18))
    A = draw(_num_with_digits(da))
    if A >= LIM:
        A = LIM - 1
    db = draw(st.integers(min_value=1, max_value=18))
    B = draw(_num_with_digits(db))
    if B >= LIM:
        B = LIM - 1
    maxL = (LIM - 1 - A) // B + 1
    if maxL < 1:
        maxL = 1
    L = draw(st.one_of(
        st.integers(min_value=1, max_value=maxL),
        st.sampled_from([1, maxL, max(1, maxL // 2), min(maxL, 2)]),
        st.integers(min_value=1, max_value=min(maxL, 1000)),
    ))
    # guarantee validity
    while A + B * (L - 1) >= LIM:
        L -= 1
    if L < 1:
        L = 1
    M = draw(st.one_of(
        st.integers(min_value=2, max_value=10**9),
        st.sampled_from([2, 3, 10, 10**9, 998244353, 1000000007 % (10**9 + 1), 999999937, 10007]),
    ))
    if M > 10**9:
        M = 10**9
    return f"{L} {A} {B} {M}\n"


def inputs():
    return _case()

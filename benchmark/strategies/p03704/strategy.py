import hypothesis.strategies as st


def _rev(n):
    # Reverse the decimal digits of n (leading zeros drop out).
    return int(str(n)[::-1])


@st.composite
def _from_N(draw):
    # Build D = rev(N) - N, so the answer is nonzero; fall back to a random D otherwise.
    n = draw(st.integers(min_value=1, max_value=999999999))
    d = _rev(n) - n
    if d <= 0 or d >= 10**9:
        d = draw(st.integers(min_value=1, max_value=10**9 - 1))
    return d


@st.composite
def _structured(draw):
    # Hand-pick digits so the first/last digit sum is 9 or 10, then maybe add trailing zeros.
    L = draw(st.integers(min_value=2, max_value=9))
    h = draw(st.integers(min_value=1, max_value=9))
    c = draw(st.sampled_from([9, 10]))
    t = c - h
    if t < 0 or t > 9:
        t = 9 - h
    mid = draw(st.lists(st.integers(0, 9), min_size=L - 2, max_size=L - 2))
    digits = [h] + mid + [t]
    d = int("".join(map(str, digits)))
    tz = draw(st.integers(min_value=0, max_value=2))
    d = d * (10**tz)
    if d >= 10**9 or d < 1:
        d = int("".join(map(str, digits)))
    if d >= 10**9:
        d = 10**9 - 1
    return d


def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=10**9 - 1),
        st.integers(min_value=1, max_value=1000),
        _from_N(),
        _structured(),
    ).map(lambda d: f"{d}\n")


EXAMPLES = [
    "63\n",
    "75\n",
    "864197532\n",
    "1\n",
    "9\n",
    "90\n",
    "999999999\n",
    "18\n",
    "900000000\n",
    "10\n",
]

from hypothesis import strategies as st

EXAMPLES = [
    "3\n1 2 3\n",
    "5\n3 11 14 5 13\n",
    "1\n1\n",
    "2\n1 1\n",
    "2\n1000000000 1000000000\n",
    "6\n4 4 4 4 4 4\n",
    "8\n1 3 5 3 7 1 9 7\n",
    "6\n536870912 536870912 73741824 1000000000 999999999 1\n",
    "10\n2 2 6 6 10 2 14 18 30 34\n",
]

POW = [1 << k for k in range(30)]  # up to 2^29 <= 1e9


@st.composite
def _value(draw, small):
    kind = draw(st.integers(0, 3))
    if small:
        if kind == 0:
            return draw(st.sampled_from([1, 2, 4, 8, 16, 32, 64]))
        return draw(st.integers(1, 64))
    if kind == 0:
        return draw(st.sampled_from(POW))
    if kind == 1:
        return draw(st.integers(1, 10**9))
    return draw(st.integers(1, 2000))


@st.composite
def _inputs(draw):
    small = draw(st.booleans())
    n = draw(st.integers(1, 200))
    vals = []
    while len(vals) < n:
        mode = draw(st.integers(0, 4))
        if mode <= 1 and len(vals) + 2 <= n:
            # complement pair
            k = draw(st.integers(1, 7 if small else 30))
            s = 1 << k
            a = draw(st.integers(1, s - 1))
            b = s - a
            if 1 <= a <= 10**9 and 1 <= b <= 10**9:
                vals.extend([a, b])
            else:
                vals.append(draw(_value(small)))
        elif mode == 2 and vals:
            vals.append(draw(st.sampled_from(vals)))
        else:
            vals.append(draw(_value(small)))
    vals = vals[:n]
    perm = draw(st.permutations(vals))
    return f"{n}\n{' '.join(map(str, perm))}\n"


def inputs():
    return _inputs()

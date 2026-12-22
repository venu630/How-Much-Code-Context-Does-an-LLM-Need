import hypothesis.strategies as st


def _pc(x):
    return bin(x).count("1")


EXAMPLES = [
    "2 1 3\n",
    "3 2 1\n",
    "2 0 1\n",
    "3 0 7\n",
    "4 5 0\n",
    "5 0 31\n",
    "6 63 1\n",
    "8 0 255\n",
    "10 0 1023\n",
    "10 1023 1\n",
    "9 170 341\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=10))
    full = (1 << n) - 1
    mode = draw(st.sampled_from(["odd", "odd", "odd", "odd", "odd_b0", "even"]))
    a = draw(st.integers(min_value=0, max_value=full))
    if mode == "odd_b0":
        if _pc(a) % 2 == 0:
            a ^= 1
        b = 0
        return "%d %d %d\n" % (n, a, b)
    b = draw(st.integers(min_value=0, max_value=full))
    if mode == "odd":
        if (_pc(a) + _pc(b)) % 2 == 0:
            bit = draw(st.integers(min_value=0, max_value=n - 1))
            b ^= (1 << bit)
        if b == 0:
            # keep b nonzero to exercise region; flip a bit in both preserves parity
            bit = draw(st.integers(min_value=0, max_value=n - 1))
            b ^= (1 << bit)
            # restore odd parity by flipping another bit in b
            bit2 = (bit + 1) % n
            b ^= (1 << bit2)
            if b == 0:
                b = 1 << bit
                if (_pc(a) + _pc(b)) % 2 == 0:
                    a ^= (1 << ((bit + 1) % n))
    else:
        if (_pc(a) + _pc(b)) % 2 == 1:
            bit = draw(st.integers(min_value=0, max_value=n - 1))
            b ^= (1 << bit)
        if a == b:
            b ^= 3  # n >= 2, keeps parity even
    assert a != b
    return "%d %d %d\n" % (n, a, b)


def inputs():
    return _gen()

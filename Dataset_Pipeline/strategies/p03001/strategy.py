# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 3 1 2\n",
    "2 2 1 1\n",
    "1 1 0 0\n",
    "1 1 1 1\n",
    "1000000000 1000000000 500000000 500000000\n",
    "1000000000 1000000000 0 1000000000\n",
    "3 5 1 2\n",
    "999999999 1000000000 499999999 500000000\n",
]


@st.composite
def _gen(draw):
    big = st.integers(1, 10**9)
    small = st.integers(1, 10)
    W = draw(st.one_of(small, big))
    H = draw(st.one_of(small, big))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        # center (make even if possible)
        if W % 2 == 1 and W < 10**9:
            W += 1
        if H % 2 == 1 and H < 10**9:
            H += 1
        x = W // 2
        y = H // 2
    elif mode == 1:
        x = draw(st.integers(0, W))
        y = draw(st.integers(0, H))
    elif mode == 2:
        x = draw(st.sampled_from([0, W]))
        y = draw(st.sampled_from([0, H]))
    else:
        x = min(W, max(0, W // 2 + draw(st.integers(-1, 1))))
        y = min(H, max(0, H // 2 + draw(st.integers(-1, 1))))
    return f"{W} {H} {x} {y}\n"


def inputs():
    return _gen()

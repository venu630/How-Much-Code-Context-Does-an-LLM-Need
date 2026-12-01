# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = (1 << 60) - 1

def _fmt(a):
    return f"{len(a)}\n{' '.join(map(str, a))}\n"

EXAMPLES = [
    "3\n3 6 5\n",
    "4\n23 36 66 65\n",
    "20\n1008288677408720767 539403903321871999 1044301017184589821 215886900497862655 504277496111605629 972104334925272829 792625803473366909 972333547668684797 467386965442856573 755861732751878143 1151846447448561405 467257771752201853 683930041385277311 432010719984459389 319104378117934975 611451291444233983 647509226592964607 251832107792119421 827811265410084479 864032478037725181\n",
    "2\n0 0\n",
    "2\n%d %d\n" % (MAXV, MAXV),
    "2\n0 %d\n" % MAXV,
    _fmt([1 << i for i in range(60)]),
    _fmt([MAXV] * 200),
    _fmt([(i * 2654435761) % (1 << 60) for i in range(200)]),
]

@st.composite
def _gen(draw):
    n = draw(st.integers(2, 200))
    mode = draw(st.integers(0, 4))
    if mode == 0:
        vals = st.integers(0, MAXV)
    elif mode == 1:
        b = draw(st.integers(1, 60))
        vals = st.integers(0, (1 << b) - 1)
    elif mode == 2:
        vals = st.integers(0, 7)
    elif mode == 3:
        pool = draw(st.lists(st.integers(0, MAXV), min_size=1, max_size=5))
        vals = st.sampled_from(pool)
    else:
        vals = st.one_of(st.just(0), st.just(MAXV),
                         st.integers(0, 59).map(lambda i: 1 << i),
                         st.integers(0, MAXV))
    a = draw(st.lists(vals, min_size=n, max_size=n))
    return _fmt(a)

def inputs():
    return _gen()

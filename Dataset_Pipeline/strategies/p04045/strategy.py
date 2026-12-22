# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1000 8\n1 3 4 5 6 7 8 9\n",
    "9999 1\n0\n",
    "1 1\n0\n",
    "1 1\n1\n",
    "5 9\n0 1 2 3 4 6 7 8 9\n",
    "123 3\n1 2 3\n",
    "8000 8\n0 1 2 3 4 5 6 7\n",
    "999 2\n0 9\n",
    "4321 5\n0 2 4 6 8\n",
]


def _has_answer(n, ds):
    s = set(str(d) for d in ds)
    for m in range(n, 10000):
        if not (set(str(m)) & s):
            return True
    return False


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(min_value=1, max_value=9999),
        st.integers(min_value=1, max_value=20),
        st.sampled_from([1, 9, 10, 99, 100, 999, 1000, 5000, 8888, 9999]),
    ))
    k = draw(st.integers(min_value=1, max_value=9))
    ds = sorted(draw(st.lists(st.integers(min_value=0, max_value=9),
                              min_size=k, max_size=k, unique=True)))
    if ds == list(range(1, 10)):
        ds = ds[1:]
    if not _has_answer(n, ds):
        # allow digit 9 so that 9999 or similar is reachable
        ds = [d for d in ds if d != 9]
        if not ds:
            ds = [0]
        if not _has_answer(n, ds):
            ds = [0] if n <= 9999 and '0' not in str(n) else [1]
            if not _has_answer(n, ds):
                ds = [0]
                n = 1
    return "%d %d\n%s\n" % (n, len(ds), " ".join(map(str, ds)))


def inputs():
    return _gen()

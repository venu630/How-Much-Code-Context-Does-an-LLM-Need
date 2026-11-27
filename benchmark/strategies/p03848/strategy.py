import hypothesis.strategies as st


def _fmt(arr):
    return f"{len(arr)}\n{' '.join(map(str, arr))}\n"


def _valid(n):
    return [abs(2 * i - (n - 1)) for i in range(n)]


@st.composite
def _valid_strat(draw):
    n = draw(st.integers(1, 200))
    arr = draw(st.permutations(_valid(n)))
    return _fmt(list(arr))


@st.composite
def _pairs_strat(draw):
    # Passes the first check (singleton count == n % 2), so it enters the loop.
    n = draw(st.integers(1, 200))
    arr = []
    if n % 2 == 1:
        # The single value is usually 0, but sometimes another value,
        # so the "v == 1 and k != 0" branch also gets hit.
        single = draw(st.one_of(st.just(0), st.integers(0, n - 1)))
        arr.append(single)
    m = n // 2
    mode = draw(st.integers(0, 3))
    base = _valid(n)
    pair_vals = sorted(set(v for v in base if v != 0))
    pairs = []
    for i in range(m):
        if mode == 0 and i < len(pair_vals):
            pairs.append(pair_vals[i])
        elif mode == 1:
            # These values have the correct parity, but repeats are possible
            # (count becomes 4).
            cands = pair_vals if pair_vals else [0]
            pairs.append(draw(st.sampled_from(cands)))
        else:
            pairs.append(draw(st.integers(0, n - 1)))
    for p in pairs:
        arr.extend([p, p])
    # Fix the case where the singleton value is also used in a pair.
    arr = draw(st.permutations(arr))
    return _fmt(list(arr))


@st.composite
def _perturbed_strat(draw):
    n = draw(st.integers(2, 200))
    arr = _valid(n)
    k = draw(st.integers(1, 3))
    for _ in range(k):
        idx = draw(st.integers(0, n - 1))
        arr[idx] = draw(st.integers(0, n - 1))
    arr = draw(st.permutations(arr))
    return _fmt(list(arr))


@st.composite
def _random_strat(draw):
    n = draw(st.integers(1, 30))
    arr = draw(st.lists(st.integers(0, n - 1), min_size=n, max_size=n))
    return _fmt(arr)


def inputs():
    return st.one_of(
        _valid_strat(),
        _pairs_strat(),
        _pairs_strat(),
        _perturbed_strat(),
        _random_strat(),
    )


EXAMPLES = [
    "5\n2 4 4 0 2\n",
    "7\n6 4 0 2 4 0 2\n",
    "8\n7 5 1 1 7 3 5 3\n",
    "1\n0\n",
    "2\n1 1\n",
    "2\n0 0\n",
    "3\n2 2 2\n",
    "4\n3 3 3 3\n",
    "5\n2 2 4 4 4\n",
    "6\n1 1 3 3 4 4\n",
]

import hypothesis.strategies as st


def _is_pow2(x):
    return x > 0 and (x & (x - 1)) == 0


def _in_region(n):
    return not _is_pow2(n) and not _is_pow2(n + 1)


EXAMPLES = [
    "3\n",
    "1\n",
    "5\n",
    "6\n",
    "10\n",
    "12\n",
    "100000\n",
    "99999\n",
    "2\n",
    "9\n",
]


def inputs():
    region_small = st.integers(min_value=5, max_value=300).filter(_in_region)
    region_large = st.integers(min_value=300, max_value=100000).filter(_in_region)
    special = st.sampled_from(
        [1, 2, 3, 4, 7, 8, 15, 16, 31, 32, 63, 64, 1023, 1024, 65535, 65536, 100000]
    )
    any_small = st.integers(min_value=1, max_value=50)
    n_strat = st.one_of(
        region_small, region_small, region_small, region_large, special, any_small
    )
    return n_strat.map(lambda n: f"{n}\n")

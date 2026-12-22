from hypothesis import strategies as st

EXAMPLES = [
    "25\n",
    "1\n",
    "100\n",
    "2020\n",
    "200000\n",
    "99\n",
    "109\n",
    "999\n",
    "10000\n",
    "123451\n",
]

def inputs():
    special = st.sampled_from([1, 9, 10, 11, 99, 100, 101, 109, 190, 999, 1000, 1001,
                               9999, 10000, 99999, 100000, 199999, 200000, 123456, 191919])
    small = st.integers(min_value=1, max_value=99)
    mid = st.integers(min_value=100, max_value=9999)
    big = st.integers(min_value=10000, max_value=200000)
    n = st.one_of(special, small, mid, mid, big, big)
    return n.map(lambda x: f"{x}\n")

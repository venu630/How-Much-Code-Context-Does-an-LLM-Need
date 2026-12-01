import hypothesis.strategies as st


def _fmt(nums):
    return f"{len(nums)}\n" + " ".join(map(str, nums)) + "\n"


EXAMPLES = [
    "10\n1 2 3 4 5 6 7 8 9 10\n",
    "5\n22 100 42 3 86\n",
    "6\n15 21 36 10 34 5\n",
    "4\n100000 99999 8 1\n",
    "4\n1 2 3 4\n",
    "4\n100000000 99999999 99999998 99999997\n",
    "4\n1 2 99999999 100000000\n",
    _fmt(list(range(100000000, 100000000 - 200, -1))),
    _fmt([i * 500000 + 1 for i in range(200)]),
    "7\n1 100000000 50000000 50000001 3 7 99999990\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=4, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=4))
    if mode == 0:
        hi = 10 ** 8
        nums = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n, unique=True))
    elif mode == 1:
        hi = draw(st.integers(min_value=n, max_value=max(n, 3 * n)))
        nums = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n, unique=True))
    elif mode == 2:
        # clustered near top
        lo = 10 ** 8 - draw(st.integers(min_value=n, max_value=10 * n))
        nums = draw(st.lists(st.integers(max(1, lo), 10 ** 8), min_size=n, max_size=n, unique=True))
    elif mode == 3:
        # mix of a close pair and large values
        base = draw(st.integers(1, 10 ** 8 - 1))
        nums = {base, base + 1}
        rest = draw(st.lists(st.integers(1, 10 ** 8), min_size=n - 2, max_size=n - 2, unique=True))
        for x in rest:
            if len(nums) >= n:
                break
            nums.add(x)
        k = 1
        while len(nums) < n:
            if k not in nums:
                nums.add(k)
            k += 1
        nums = list(nums)
    else:
        # consecutive block
        start = draw(st.integers(1, 10 ** 8 - n + 1))
        nums = list(range(start, start + n))
    nums = draw(st.permutations(nums))
    return _fmt(list(nums))


def inputs():
    return _gen()

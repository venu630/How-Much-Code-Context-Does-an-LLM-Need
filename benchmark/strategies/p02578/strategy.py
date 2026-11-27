# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5\n2 1 5 4 3\n",
    "5\n3 3 3 3 3\n",
    "1\n1\n",
    "1\n1000000000\n",
    "2\n1000000000 1\n",
    "2\n1 1000000000\n",
    "6\n6 5 4 3 2 1\n",
    "6\n1 2 3 4 5 6\n",
    "8\n5 1 5 2 7 3 7 1\n",
    "200\n" + " ".join(str(1000000000 - i) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["small", "big", "dec", "inc", "runs", "mixed"]))
    if mode == "small":
        a = draw(st.lists(st.integers(1, 5), min_size=n, max_size=n))
    elif mode == "big":
        a = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    elif mode == "dec":
        a = sorted(draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n)), reverse=True)
    elif mode == "inc":
        a = sorted(draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n)))
    elif mode == "runs":
        a = []
        while len(a) < n:
            peak = draw(st.integers(1, 10**9))
            a.append(peak)
            k = draw(st.integers(0, 6))
            for _ in range(k):
                if len(a) >= n:
                    break
                a.append(draw(st.integers(1, peak)))
        a = a[:n]
    else:
        hi = draw(st.sampled_from([2, 10, 100, 10**9]))
        a = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()

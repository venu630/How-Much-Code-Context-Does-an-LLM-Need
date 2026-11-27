# MASK_UNREACHABLE
from hypothesis import strategies as st

PRIMES = [p for p in range(2, 10001) if all(p % d for d in range(2, int(p ** 0.5) + 1))]

EXAMPLES = [
    "4 3\n3543\n",
    "4 2\n2020\n",
    "20 11\n33883322005544116655\n",
    "1 2\n0\n",
    "1 5\n7\n",
    "5 5\n50505\n",
    "6 9973\n000000\n",
    "10 7\n1234567890\n",
    "200 3\n" + "0123456789" * 20 + "\n",
    "200 13\n" + "9" * 200 + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    p = draw(st.one_of(
        st.sampled_from([2, 3, 5, 7, 11, 13]),
        st.sampled_from(PRIMES),
        st.sampled_from([9973, 9967, 101, 37]),
    ))
    alpha = draw(st.sampled_from(["0123456789", "0", "05", "13579", "09"]))
    s = draw(st.text(alphabet=alpha, min_size=n, max_size=n))
    return f"{n} {p}\n{s}\n"


def inputs():
    return _gen()

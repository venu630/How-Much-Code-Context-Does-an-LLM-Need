# MASK_UNREACHABLE
from hypothesis import strategies as st


def _triples():
    res = []
    for a in range(1, 101):
        for b in range(1, 101):
            c2 = a * a + b * b
            c = int(round(c2 ** 0.5))
            while c * c > c2:
                c -= 1
            while (c + 1) * (c + 1) <= c2:
                c += 1
            if c * c == c2 and c <= 100 and (a * b) % 2 == 0:
                res.append((a, b, c))
    return res


EXAMPLES = [
    "3 4 5\n",
    "4 3 5\n",
    "5 12 13\n",
    "45 28 53\n",
    "60 80 100\n",
    "80 60 100\n",
    "28 96 100\n",
    "65 72 97\n",
]


def inputs():
    return st.sampled_from(_triples()).map(lambda t: "%d %d %d\n" % t)

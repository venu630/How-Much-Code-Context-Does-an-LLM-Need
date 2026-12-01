import string
from hypothesis import strategies as st

EXAMPLES = [
    "3\ncbaa\ndaacc\nacacac\n",
    "3\na\naa\nb\n",
    "1\na\n",
    "1\nzyxwvutsrqponmlkjihgfedcbaabcdefghijklmnopqrstuvwxyz\n",
    "2\nabc\nxyz\n",
    "50\n" + "\n".join(["a" * 50] * 50) + "\n",
    "50\n" + "\n".join([(string.ascii_lowercase * 2)[i % 26:(i % 26) + 50 if (i % 26) + 50 <= 52 else 52][:50] or "a" for i in range(50)]) + "\n",
    "4\nzzz\nzz\nz\nzzzz\n",
    "2\nba\nab\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=50))
    mode = draw(st.sampled_from(["small", "full", "disjoint", "single"]))
    if mode == "small":
        k = draw(st.integers(min_value=1, max_value=4))
        alpha = draw(st.lists(st.sampled_from(string.ascii_lowercase), min_size=k, max_size=k, unique=True))
        maxlen = draw(st.integers(min_value=1, max_value=50))
        strs = [
            "".join(draw(st.lists(st.sampled_from(alpha), min_size=1, max_size=maxlen)))
            for _ in range(n)
        ]
    elif mode == "full":
        maxlen = draw(st.integers(min_value=1, max_value=50))
        strs = [
            "".join(draw(st.lists(st.sampled_from(string.ascii_lowercase), min_size=1, max_size=maxlen)))
            for _ in range(n)
        ]
    elif mode == "disjoint":
        n = max(n, 2)
        a = draw(st.sampled_from(string.ascii_lowercase))
        b = draw(st.sampled_from([c for c in string.ascii_lowercase if c != a]))
        strs = []
        for i in range(n):
            if i == 0:
                strs.append(a * draw(st.integers(1, 50)))
            elif i == 1:
                strs.append(b * draw(st.integers(1, 50)))
            else:
                strs.append("".join(draw(st.lists(st.sampled_from(string.ascii_lowercase), min_size=1, max_size=20))))
        perm = draw(st.permutations(list(range(n))))
        strs = [strs[p] for p in perm]
    else:
        c = draw(st.sampled_from(string.ascii_lowercase))
        strs = [c * draw(st.integers(1, 50)) for _ in range(n)]
    return str(n) + "\n" + "\n".join(strs) + "\n"


def inputs():
    return _gen()

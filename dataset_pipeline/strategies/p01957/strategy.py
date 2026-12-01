import string
import itertools
from hypothesis import strategies as st


def _left_chain(letters):
    s = letters[0]
    for c in letters[1:]:
        s = "[" + s + "-" + c + "]"
    return s


def _chain_input(letters, wins):
    s = _left_chain(letters)
    lines = [s] + ["%s %d" % (c, w) for c, w in zip(letters, wins)]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "[[m-y]-[a-o]]\no 0\na 1\ny 2\nm 0\n",
    "[[r-i]-[m-e]]\ne 0\nr 1\ni 1\nm 2\n",
    "[a-b]\na 1\nb 0\n",
    "[a-b]\na 0\nb 0\n",
    "[a-b]\na 1\nb 1\n",
    "[[[[a-b]-c]-d]-e]\ne 0\nd 0\nc 0\nb 0\na 4\n",
    "[[[[a-b]-c]-d]-e]\na 1\nb 0\nc 1\nd 1\ne 1\n",
    _chain_input(string.ascii_lowercase, [25] + [0] * 25),
    _chain_input(string.ascii_lowercase, [0] * 25 + [26]),
    "[[[a-b]-[c-d]]-[[e-f]-[g-h]]]\na 3\nb 0\nc 1\nd 0\ne 2\nf 0\ng 0\nh 1\n",
]


@st.composite
def inputs(draw):
    n = draw(st.integers(2, 26))
    perm = draw(st.permutations(list(string.ascii_lowercase)))
    letters = list(perm[:n])
    wins = {c: 0 for c in letters}

    def build(lst):
        if len(lst) == 1:
            return lst[0], lst[0]
        k = draw(st.integers(1, len(lst) - 1))
        s1, w1 = build(lst[:k])
        s2, w2 = build(lst[k:])
        w = draw(st.sampled_from([w1, w2]))
        wins[w] += 1
        return "[" + s1 + "-" + s2 + "]", w

    s, _ = build(letters)
    mode = draw(st.sampled_from(["valid", "valid", "perturb", "perturb", "swap", "random"]))
    if mode == "perturb":
        cnt = draw(st.integers(1, 2))
        for _ in range(cnt):
            c = draw(st.sampled_from(letters))
            delta = draw(st.sampled_from([-1, 1, 2]))
            wins[c] = min(26, max(0, wins[c] + delta))
    elif mode == "swap":
        a = draw(st.sampled_from(letters))
        b = draw(st.sampled_from(letters))
        wins[a], wins[b] = wins[b], wins[a]
    elif mode == "random":
        for c in letters:
            wins[c] = draw(st.integers(0, min(26, n)))
    order = draw(st.permutations(letters))
    lines = [s] + ["%s %d" % (c, wins[c]) for c in order]
    return "\n".join(lines) + "\n"

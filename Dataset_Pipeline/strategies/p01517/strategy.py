import string
import itertools
from hypothesis import strategies as st

LETTERS = string.ascii_letters


def _fmt(names, strengths, adj):
    n = len(names)
    lines = [str(n)]
    for i in range(n):
        nb = [names[j] for j in adj[i]]
        lines.append(" ".join([names[i], str(strengths[i]), str(len(nb))] + nb))
    return lines


@st.composite
def _dataset(draw):
    n = draw(st.one_of(st.integers(1, 3), st.integers(2, 12), st.integers(2, 30)))
    names = draw(st.lists(st.text(alphabet=LETTERS, min_size=1, max_size=16),
                          min_size=n, max_size=n, unique=True))
    strengths = draw(st.lists(st.one_of(st.integers(0, 1000), st.sampled_from([0, 1, 1000])),
                              min_size=n, max_size=n))
    p = draw(st.sampled_from([0, 5, 10, 20, 35, 50, 80, 100]))
    pairs = list(itertools.combinations(range(n), 2))
    rolls = draw(st.lists(st.integers(0, 99), min_size=len(pairs), max_size=len(pairs)))
    adj = [[] for _ in range(n)]
    for (a, b), r in zip(pairs, rolls):
        if r < p:
            adj[a].append(b)
            adj[b].append(a)
    rev = draw(st.booleans())
    if rev:
        adj = [lst[::-1] for lst in adj]
    return _fmt(names, strengths, adj)


@st.composite
def _inputs(draw):
    k = draw(st.integers(1, 3))
    lines = []
    for _ in range(k):
        lines.extend(draw(_dataset()))
    lines.append("0")
    return "\n".join(lines) + "\n"


def inputs():
    return _inputs()


SAMPLE = """7
INTERCAL 10 3 Chef Piet COW
Chef 7 3 INTERCAL Piet COW
Piet 6 2 INTERCAL Chef
COW 7 2 INTERCAL Chef
J 6 1 A
A 12 1 J
Grass 0 0
7
Qin 105 4 Zhao Wei Han Chu
Zhao 81 4 Qin Wei Qi Yan
Wei 70 5 Qin Zhao Han Qi Chu
Han 45 3 Qin Wei Chu
Qi 79 4 Zhao Wei Chu Yan
Chu 102 4 Qin Wei Han Qi
Yan 53 2 Zhao Qi
14
Magadha 98 8 Macedonia Kalinga Surashtra Ashmaka Kantala Andhra Gangaridai Kamapura
Macedonia 79 2 Magadha Surashtra
Kalinga 51 2 Magadha Andhra
Surashtra 13 3 Magadha Macedonia Ashmaka
Ashmaka 11 3 Magadha Surashtra Kantala
Kantala 12 3 Magadha Ashmaka Andhra
Andhra 14 3 Magadha Kantala Kalinga
Cholas 15 3 Cheras Pandyas Anuradhapuras
Cheras 8 2 Cholas Pandyas
Pandyas 10 3 Cholas Cheras Anuradhapuras
Anuradhapuras 7 2 Cholas Pandyas
Gangaridai 20 3 Magadha Kamapura Arakan
Kamapura 18 2 Magadha Gangaridai
Arakan 7 1 Gangaridai
0
"""


def _name(i):
    s = ""
    i += 1
    while i > 0:
        i -= 1
        s = LETTERS[i % 52] + s
        i //= 52
    return "N" + s


def _build(n, edges, strengths):
    names = [_name(i) for i in range(n)]
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    return _fmt(names, strengths, adj)


def _ex(datasets):
    lines = []
    for d in datasets:
        lines.extend(d)
    lines.append("0")
    return "\n".join(lines) + "\n"


# N=1
_E1 = "1\nA 500 0\n0\n"
# N=2 isolated / adjacent
_E2 = _ex([_build(2, [], [3, 1000]), _build(2, [(0, 1)], [0, 1000])])
# 40 isolated nodes (all go into kr)
_E3 = _ex([_build(40, [], [1000] * 40)])
# Star around own country, N=40
_E4 = _ex([_build(40, [(0, i) for i in range(1, 40)], [i * 7 % 1001 for i in range(40)])])
# Path of 20 (not touching home except first)
_E5 = _ex([_build(20, [(i, i + 1) for i in range(1, 19)], [(i * 37) % 1001 for i in range(20)])])
# Matching of 24 nodes plus home
_E6 = _ex([_build(25, [(2 * i + 1, 2 * i + 2) for i in range(12)], [(i * 53) % 1001 for i in range(25)])])
# Complete graph on 12
_E7 = _ex([_build(12, list(itertools.combinations(range(12), 2)), [(i * 91) % 1001 for i in range(12)])])
# Cycle of 16 with chords, zeros
_E8 = _ex([_build(16, [(i, (i + 1) % 16) for i in range(16)] + [(i, (i + 5) % 16) for i in range(0, 16, 3)],
                  [0] * 8 + [1000] * 8)])

EXAMPLES = [SAMPLE, _E1, _E2, _E3, _E4, _E5, _E6, _E7, _E8]

import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "6/2*(1+2)\n1-1-1\n(1-1-1)/2\n#\n",
    "0\n#\n",
    "(5)\n((7))\n#\n",
    "2/1-1\n1+2*3-4/2\n#\n",
    "1-1+1-1+1-1+1-1+1-1\n#\n",
    "999*999*999\n100000*10000/1\n#\n",
    "((1-2)*3)/(4-6)+7\n9/3/2-1*(2+3)\n#\n",
    "1*2*3*4*5*6*7*8*9\n#\n",
    "(1+(2-(3*(4/2))))\n0-5/2\n#\n",
]

LIMIT = 10 ** 9


def _combine(a, b, op):
    res = set()
    if op == '+':
        for x in a:
            for y in b:
                res.add(x + y)
    elif op == '-':
        for x in a:
            for y in b:
                res.add(x - y)
    elif op == '*':
        for x in a:
            for y in b:
                res.add(x * y)
    else:
        for y in b:
            if y == 0:
                continue
            for x in a:
                q = abs(x) // abs(y)
                if (x < 0) != (y < 0):
                    q = -q
                res.add(q)
    return res


def _end(node):
    if node[0] == 'n':
        return node[1]
    return _end(node[1][-1])


def _render(node, nums, ops):
    if node[0] == 'n':
        s = str(nums[node[1]])
        vals = {nums[node[1]]}
        if node[2]:
            s = "(" + s + ")"
        return s, vals
    children = node[1]
    strs = []
    sets = []
    cops = []
    for idx, c in enumerate(children):
        cs, cv = _render(c, nums, ops)
        strs.append(cs)
        sets.append(cv)
        if idx < len(children) - 1:
            cops.append(ops[_end(c)])
    s = strs[0]
    for k in range(len(cops)):
        s += cops[k] + strs[k + 1]
    k = len(sets)
    dp = [[None] * k for _ in range(k)]
    for i in range(k):
        dp[i][i] = sets[i]
    for length in range(2, k + 1):
        for i in range(0, k - length + 1):
            j = i + length - 1
            acc = set()
            for m in range(i, j):
                acc |= _combine(dp[i][m], dp[m + 1][j], cops[m])
            dp[i][j] = acc
    if node[2]:
        s = "(" + s + ")"
    return s, dp[0][k - 1]


def _build(draw, l, r, depth):
    if l == r:
        return ('n', l, draw(st.integers(0, 9)) == 0)
    if depth > 3:
        cuts = []
    else:
        cuts = sorted(set(draw(st.lists(st.integers(l, r - 1), max_size=r - l))))
    if not cuts:
        children = [('n', i, False) for i in range(l, r + 1)]
        return ('g', children, draw(st.integers(0, 3)) != 0)
    pieces = []
    a = l
    for c in cuts:
        pieces.append((a, c))
        a = c + 1
    pieces.append((a, r))
    children = [_build(draw, x, y, depth + 1) for (x, y) in pieces]
    return ('g', children, draw(st.integers(0, 3)) != 0)


@st.composite
def _expr(draw):
    n = draw(st.integers(0, 9))
    nums = draw(st.lists(
        st.one_of(st.integers(0, 9), st.integers(0, 9), st.integers(0, 999)),
        min_size=n + 1, max_size=n + 1))
    while True:
        p = 1
        for x in nums:
            p *= (x + 1)
        if p <= LIMIT + 1:
            break
        mi = max(range(len(nums)), key=lambda i: nums[i])
        nums[mi] = nums[mi] // 2
    ops = draw(st.lists(st.sampled_from("+-*/"), min_size=n, max_size=n))
    if n == 0:
        root = ('n', 0, draw(st.booleans()))
    else:
        root = _build(draw, 0, n, 0)
    s, vals = _render(root, nums, ops)
    if not vals:
        ops = ['*' if o == '/' else o for o in ops]
        s, vals = _render(root, nums, ops)
    if len(s) > 200:
        children = [('n', i, False) for i in range(0, n + 1)]
        root = ('g', children, False) if n > 0 else ('n', 0, False)
        s, vals = _render(root, nums, ops)
        if not vals:
            ops = ['*' if o == '/' else o for o in ops]
            s, vals = _render(root, nums, ops)
    return s


@st.composite
def _input(draw):
    exprs = draw(st.lists(_expr(), min_size=1, max_size=4))
    return "\n".join(exprs) + "\n#\n"


def inputs():
    return _input()

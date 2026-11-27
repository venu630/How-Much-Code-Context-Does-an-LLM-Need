import hypothesis.strategies as st

SOLVED = [1]*9 + [2]*3 + [4]*3 + [6]*3 + [5]*3 + [3]*9

def _stickers():
    S = {}
    top = {1:(-1,1),2:(0,1),3:(1,1),4:(-1,0),5:(0,0),6:(1,0),7:(-1,-1),8:(0,-1),9:(1,-1)}
    bot = {22:(1,-1),23:(0,-1),24:(-1,-1),25:(1,0),26:(0,0),27:(-1,0),28:(1,1),29:(0,1),30:(-1,1)}
    for k, (x, y) in top.items():
        S[k] = (x, y, (0, 0, 1))
    for k, (x, y) in bot.items():
        S[k] = (x, y, (0, 0, -1))
    for k, (x, y) in {13:(1,-1),14:(1,0),15:(1,1)}.items():
        S[k] = (x, y, (1, 0, 0))
    for k, (x, y) in {16:(-1,1),17:(-1,0),18:(-1,-1)}.items():
        S[k] = (x, y, (-1, 0, 0))
    for k, (x, y) in {19:(1,1),20:(0,1),21:(-1,1)}.items():
        S[k] = (x, y, (0, 1, 0))
    for k, (x, y) in {10:(-1,-1),11:(0,-1),12:(1,-1)}.items():
        S[k] = (x, y, (0, -1, 0))
    return S

def _perms():
    S = _stickers()
    inv = {v: k for k, v in S.items()}
    perms = []
    for axis, s in [('y', 1), ('x', 1), ('y', -1), ('x', -1)]:
        mp = {}
        for k, (x, y, n) in S.items():
            if axis == 'y' and y == s:
                dest = (-x, y, (-n[0], n[1], -n[2]))
            elif axis == 'x' and x == s:
                dest = (x, -y, (n[0], -n[1], -n[2]))
            else:
                dest = (x, y, n)
            mp[k] = inv[dest]
        perms.append(mp)
    return perms

def _apply(state, moves, perms):
    st_ = list(state)
    for m in moves:
        mp = perms[m]
        new = [0] * 30
        for src, dst in mp.items():
            new[dst - 1] = st_[src - 1]
        st_ = new
    return st_

@st.composite
def _gen(draw):
    perms = _perms()
    n = draw(st.integers(min_value=1, max_value=30))
    lines = [str(n)]
    for _ in range(n):
        if draw(st.integers(min_value=0, max_value=9)) == 0:
            L = 0
        else:
            L = draw(st.integers(min_value=1, max_value=20))
        moves = draw(st.lists(st.integers(min_value=0, max_value=3), min_size=L, max_size=L))
        state = _apply(SOLVED, moves, perms)
        lines.append(" ".join(map(str, state)))
    return "\n".join(lines) + "\n"

def inputs():
    return _gen()

_S0 = "1 1 1 1 1 1 1 1 1 2 2 2 4 4 4 6 6 6 5 5 5 3 3 3 3 3 3 3 3 3"
_S1 = "3 3 3 1 1 1 1 1 1 2 2 2 4 4 6 4 6 6 5 5 5 3 3 3 3 3 3 1 1 1"
_S2 = "3 3 3 1 1 3 1 1 1 2 2 5 6 4 4 4 6 6 2 5 5 3 3 3 1 3 3 1 1 1"
_S7 = "1 3 1 3 1 3 3 1 3 2 2 2 6 4 4 6 6 4 5 5 5 1 3 1 1 3 1 3 1 3"
_M2 = "1 1 1 1 1 1 3 3 3 2 2 2 6 4 4 6 6 4 5 5 5 1 1 1 3 3 3 3 3 3"
_M1 = "1 1 3 1 1 3 1 1 3 2 2 5 4 4 4 6 6 6 2 5 5 1 3 3 1 3 3 1 3 3"
_M3 = "3 1 1 3 1 1 3 1 1 5 2 2 4 4 4 6 6 6 5 5 2 3 3 1 3 3 1 3 3 1"

EXAMPLES = [
    "4\n" + _S0 + "\n" + _S1 + "\n" + _S2 + "\n" + _S7 + "\n",
    "1\n" + _S0 + "\n",
    "1\n" + _S7 + "\n",
    "4\n" + _S1 + "\n" + _M1 + "\n" + _M2 + "\n" + _M3 + "\n",
    "1\n" + _M2 + "\n",
    "2\n" + _S2 + "\n" + _M3 + "\n",
    "30\n" + "\n".join([_S7, _S2, _S1, _M1, _M2, _M3] * 5) + "\n",
    "3\n" + _S7 + "\n" + _S7 + "\n" + _S0 + "\n",
]

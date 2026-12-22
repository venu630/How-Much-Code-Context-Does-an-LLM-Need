# MASK_UNREACHABLE
from hypothesis import strategies as st


def _is_pow2(x):
    return x > 0 and (x & (x - 1)) == 0


def _fmt(C, progs):
    T = max(t for _, t, _ in progs)
    if _is_pow2(T + 1):
        progs = [(s + 1, t + 1, c) for s, t, c in progs]
    lines = [f"{len(progs)} {C}"] + [f"{s} {t} {c}" for s, t, c in progs]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 2\n1 7 2\n7 8 1\n8 12 1\n",
    "3 4\n1 3 2\n3 4 4\n1 4 3\n",
    "9 4\n56 60 4\n33 37 2\n89 90 3\n32 43 1\n67 68 3\n49 51 3\n31 32 3\n70 71 1\n11 12 3\n",
    "1 1\n1 2 1\n",
    "30 30\n" + "".join(f"1 100 {c}\n" for c in range(1, 31)),
    "200 1\n" + "".join(f"{i} {i+1} 1\n" for i in range(1, 201)),
    "1 30\n1 5000 17\n",
    "6 3\n1 5 1\n5 9 2\n9 13 3\n2 4 2\n10 20 1\n13 17 3\n",
]


@st.composite
def _gen(draw):
    C = draw(st.integers(1, 30))
    Tmax = draw(st.sampled_from([3, 10, 50, 300, 1500]))
    progs = []
    budget = draw(st.integers(1, 200))
    used_channels = draw(st.integers(1, C))
    for ci in range(used_channels):
        if len(progs) >= budget:
            break
        c = draw(st.integers(1, C))
        if any(p[2] == c for p in progs):
            continue
        k = draw(st.integers(2, min(Tmax, 40)))
        pts = sorted(draw(st.sets(st.integers(1, Tmax), min_size=2, max_size=k)))
        for a, b in zip(pts, pts[1:]):
            if len(progs) >= budget:
                break
            if draw(st.booleans()):
                progs.append((a, b, c))
    if not progs:
        c = draw(st.integers(1, C))
        s = draw(st.integers(1, Tmax - 1))
        t = draw(st.integers(s + 1, Tmax))
        progs.append((s, t, c))
    progs = draw(st.permutations(progs))
    return _fmt(C, list(progs))


def inputs():
    return _gen()

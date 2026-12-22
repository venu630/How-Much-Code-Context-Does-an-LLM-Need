# MASK_UNREACHABLE
from hypothesis import strategies as st

def _fmt(jobs):
    return str(len(jobs)) + "\n" + "".join(f"{a} {b}\n" for a, b in jobs)

EXAMPLES = [
    "5\n2 4\n1 9\n1 8\n4 9\n3 12\n",
    "3\n334 1000\n334 1000\n334 1000\n",
    "30\n384 8895\n1725 9791\n170 1024\n4 11105\n2 6\n578 1815\n702 3352\n143 5141\n1420 6980\n24 1602\n849 999\n76 7586\n85 5570\n444 4991\n719 11090\n470 10708\n1137 4547\n455 9003\n110 9901\n15 8578\n368 3692\n104 1286\n3 4\n366 12143\n7 6649\n610 2374\n152 7324\n4 7042\n292 11386\n334 5720\n",
    "1\n1 1\n",
    "1\n2 1\n",
    "1\n1000000000 1000000000\n",
    "2\n1000000000 1000000000\n1 1000000000\n",
    _fmt([(1, i + 1) for i in range(150)]),
]

@st.composite
def _gen(draw):
    n = draw(st.integers(1, 150))
    mode = draw(st.integers(0, 2))
    jobs = []
    if mode == 0:
        hi = draw(st.sampled_from([5, 100, 10**9]))
        for _ in range(n):
            jobs.append((draw(st.integers(1, hi)), draw(st.integers(1, hi))))
    else:
        t = 0
        maxa = draw(st.sampled_from([3, 100, 10**6]))
        for _ in range(n):
            a = draw(st.integers(1, maxa))
            t += a
            slack = draw(st.integers(0, 5)) if mode == 1 else draw(st.integers(0, 1000))
            b = min(10**9, t + slack)
            jobs.append((a, b))
        jobs = draw(st.permutations(jobs))
    return _fmt(list(jobs))

def inputs():
    return _gen()

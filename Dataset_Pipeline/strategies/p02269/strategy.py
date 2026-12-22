import hypothesis.strategies as st

EXAMPLES = [
    "5\ninsert A\ninsert T\ninsert C\nfind G\nfind A\n",
    "13\ninsert AAA\ninsert AAC\ninsert AGA\ninsert AGG\ninsert TTT\nfind AAA\nfind CCC\nfind CCC\ninsert CCC\nfind CCC\ninsert T\nfind TTT\nfind T\n",
    "1\nfind A\n",
    "1\ninsert TTTTTTTTTTTT\n",
    "4\ninsert ACGTACGTACGT\nfind ACGTACGTACGT\nfind ACGTACGTACGA\nfind T\n",
    "6\ninsert G\ninsert G\ninsert G\nfind G\nfind C\nfind GG\n",
    "8\ninsert AAAAAAAAAAAA\ninsert A\ninsert AA\nfind AAAAAAAAAAAA\nfind AAA\ninsert C\ninsert T\nfind T\n",
]

_dna = st.text(alphabet="ACGT", min_size=1, max_size=12)
_short = st.text(alphabet="ACGT", min_size=1, max_size=3)


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    use_short = draw(st.booleans())
    sstrat = _short if use_short else _dna
    inserted = []
    lines = []
    for _ in range(n):
        cmd = draw(st.sampled_from(["insert", "find"]))
        if cmd == "find" and inserted and draw(st.booleans()):
            s = draw(st.sampled_from(inserted))
        elif cmd == "insert" and inserted and draw(st.integers(0, 4)) == 0:
            s = draw(st.sampled_from(inserted))
        else:
            s = draw(sstrat)
        if cmd == "insert":
            inserted.append(s)
        lines.append(cmd + " " + s)
    return str(n) + "\n" + "\n".join(lines) + "\n"


def inputs():
    return _gen()

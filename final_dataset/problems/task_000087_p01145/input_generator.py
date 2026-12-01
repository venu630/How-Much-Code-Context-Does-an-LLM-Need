import string
import itertools
import math
from hypothesis import strategies as st

VOWELS = "aiueo"
PLAIN_CONS = "kstnhmrgzdbp"  # consonants other than y, w
VOICELESS = "kstph"


@st.composite
def mora(draw):
    kind = draw(st.sampled_from(["v", "cv", "cv", "cv", "vl", "vl", "y", "w", "cyv"]))
    if kind == "v":
        return draw(st.sampled_from(VOWELS))
    if kind == "cv":
        return draw(st.sampled_from(PLAIN_CONS)) + draw(st.sampled_from(VOWELS))
    if kind == "vl":
        return draw(st.sampled_from(VOICELESS)) + draw(st.sampled_from("aiuoaiu"))
    if kind == "y":
        return "y" + draw(st.sampled_from("auo"))
    if kind == "w":
        return "wa"
    return draw(st.sampled_from(PLAIN_CONS)) + "y" + draw(st.sampled_from("auo"))


@st.composite
def phrase(draw):
    n = draw(st.integers(min_value=1, max_value=20))
    ms = [draw(mora()) for _ in range(n)]
    out = []
    for idx, m in enumerate(ms):
        out.append(m)
        last = idx == n - 1
        if last:
            sp = draw(st.sampled_from(["none", "chouon", "hatsuon", "hatsuon"]))
            if sp == "chouon":
                out.append(draw(st.sampled_from("aiu")))
            elif sp == "hatsuon":
                out.append("n")
        else:
            nxt = ms[idx + 1]
            opts = ["none", "chouon", "hatsuon", "hatsuon"]
            if nxt[0] in PLAIN_CONS and nxt[0] != "n":
                opts += ["sokuon"]
            sp = draw(st.sampled_from(opts))
            if sp == "chouon":
                out.append(draw(st.sampled_from("aiu")))
            elif sp == "hatsuon":
                if nxt[0] in VOWELS or nxt[0] == "y":
                    out.append("n'")
                else:
                    out.append("n")
            elif sp == "sokuon":
                out.append(nxt[0])
    s = "".join(out)
    assert len(s) <= 100
    return s


EXAMPLES = [
    "kusa\nhaha\nhakata\nkippu\nsasakisan\nsosonokasu\nhottokouhii\ni\n#\n",
    "zenin\nzen'in\nzennin\n#\n",
    "kan\nhon'ya\nkantan\ntango\nningen\nhan'ei\n#\n",
    "a\n#\n",
    "kyuusyuu\nkarei\nkyouto\nbiiru\nraamen\n#\n",
    "kinkan\nsun'yo\nkonnyaku\nhanwa\nsanpo\nkyan\n#\n",
    "kikukikukikukikukikukikukikukikukikukikukikukikukikukikukikukikukikukikukikukikukikukikukikukikukiku\n#\n",
    "kankankankankankankankankankankankankankankankankankankankankankankankankankankankankankankankankan\n#\n",
    "suupu\nkitte\nkippu\nhahaha\nkakato\nsakana\n#\n",
]


def inputs():
    return st.lists(phrase(), min_size=1, max_size=8).map(
        lambda ps: "\n".join(ps) + "\n#\n"
    )

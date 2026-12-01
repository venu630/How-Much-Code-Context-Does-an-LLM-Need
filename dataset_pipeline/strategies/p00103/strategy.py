from hypothesis import strategies as st

SAMPLE = "2\nHIT\nOUT\nHOMERUN\nHIT\nHIT\nHOMERUN\nHIT\nOUT\nHIT\nHIT\nHIT\nHIT\nOUT\nHIT\nHIT\nOUT\nHIT\nOUT\nOUT\n"

def _mk(innings):
    lines = [str(len(innings))]
    for inn in innings:
        lines.extend(inn)
    return "\n".join(lines) + "\n"

EXAMPLES = [
    SAMPLE,
    _mk([["OUT", "OUT", "OUT"]]),
    _mk([["HIT"] * 10 + ["OUT", "OUT", "OUT"]]),
    _mk([["HOMERUN", "OUT", "HIT", "HIT", "HIT", "HOMERUN", "OUT", "OUT"]]),
    _mk([["HIT"] * 97 + ["OUT", "OUT", "OUT"]]),
    _mk([["HOMERUN"] * 97 + ["OUT", "OUT", "OUT"]]),
    _mk([["HIT", "HIT", "HIT", "HIT", "OUT", "HOMERUN", "OUT", "OUT"],
         ["OUT", "OUT", "OUT"],
         ["HIT", "OUT", "HIT", "OUT", "HIT", "OUT"]]),
]

@st.composite
def _inning(draw):
    k = draw(st.integers(0, 60))
    ev = draw(st.lists(st.sampled_from(["HIT", "HIT", "HIT", "HOMERUN"]),
                       min_size=k, max_size=k))
    # split into 3 segments, each followed by an OUT
    c1 = draw(st.integers(0, k))
    c2 = draw(st.integers(c1, k))
    return ev[:c1] + ["OUT"] + ev[c1:c2] + ["OUT"] + ev[c2:] + ["OUT"]

@st.composite
def _gen(draw):
    innings = draw(st.lists(_inning(), min_size=1, max_size=10))
    return _mk(innings)

def inputs():
    return _gen()

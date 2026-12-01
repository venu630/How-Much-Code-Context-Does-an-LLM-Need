# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "18\nDWANGOMEDIACLUSTER\n1\n18\n",
    "18\nDDDDDDMMMMMCCCCCCC\n1\n18\n",
    "54\nDIALUPWIDEAREANETWORKGAMINGOPERATIONCORPORATIONLIMITED\n3\n20 30 40\n",
    "30\nDMCDMCDMCDMCDMCDMCDMCDMCDMCDMC\n4\n5 10 15 20\n",
    "3\nDMC\n1\n3\n",
    "3\nCMD\n2\n3 3\n",
    "5\nAAAAA\n3\n3 4 5\n",
    "200\n" + "DMC" * 66 + "DM" + "\n75\n" + " ".join(str(3 + (i * 7) % 198) for i in range(75)) + "\n",
    "200\n" + "D" * 70 + "M" * 60 + "C" * 70 + "\n5\n3 100 131 199 200\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=3, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        alpha = st.sampled_from("DMC")
    elif mode == 1:
        alpha = st.sampled_from("DMCDMCX")
    else:
        alpha = st.sampled_from(string.ascii_uppercase)
    s = "".join(draw(st.lists(alpha, min_size=n, max_size=n)))
    q = draw(st.integers(min_value=1, max_value=75))
    ks = draw(st.lists(
        st.one_of(st.integers(min_value=3, max_value=n),
                  st.sampled_from([3, n])),
        min_size=q, max_size=q))
    return f"{n}\n{s}\n{q}\n{' '.join(map(str, ks))}\n"


def inputs():
    return _gen()

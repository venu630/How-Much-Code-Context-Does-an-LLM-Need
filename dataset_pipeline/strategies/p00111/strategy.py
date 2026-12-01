import string
from hypothesis import strategies as st

ALPHABET = [chr(65 + i) for i in range(26)] + [' ', '.', ',', '-', "'", '?']

DEC_CODES = {
    'P': '111', 'E': '110', ' ': '101',
    'Q': '10011111', 'N': '10011110', 'V': '10011101', 'U': '10011100',
    'G': '10011011', 'B': '10011010', 'M': '10011001', 'J': '10011000',
    'A': '100101', 'Y': '10010011', 'X': '10010010', '-': '10010001',
    'Z': '10010000', 'R': '1000',
    'I': '0111', 'K': '0110', 'C': '0101', 'F': '01001', '.': '010001',
    'H': '010000', 'T': '00111', 'S': '00110', 'O': '00101', 'L': '00100',
    'D': '0001', ',': '000011', 'W': '000010', '?': '000001', "'": '000000',
}
SYMS = sorted(DEC_CODES.keys())
TARGET = ['Q', 'N', 'V', 'U']

EXAMPLES = [
    "?D-C'KOPUA\n",
    "?D-C'?-C'-LMGZN?FNJKN- WEYN?P'QMRWLPZLKKTPOVRGDI\n",
    "?P'QNPY?IXX?IXXK.BI -G?R'RPP'RPOVWDMW?SWUVG'-LCMGQ\n",
    "?P'QMDUEQ GADKOQ ?SWUVG'-LCMG?X?IGX,PUL.?UL.VNQQI\n",
    "T'PJ.HA\n",
    "A\n",
    "T\n",
    "T'\n",
    "?D-C'KOPUA\nT'PJ.HA\n?P'QMDUEQ GADKOQ ?SWUVG'-LCMG?X?IGX,PUL.?UL.VNQQI\n",
    ("T'PJ.HA" * 28 + "T'PJ") + "\n",
]


def _finalize(s):
    s = s.rstrip(' ')
    if not s:
        s = 'A'
    return s[:200].rstrip(' ') or 'A'


@st.composite
def _line_from_symbols(draw):
    n = draw(st.integers(min_value=1, max_value=60))
    syms = draw(st.lists(
        st.one_of(st.sampled_from(TARGET), st.sampled_from(SYMS)),
        min_size=n, max_size=n))
    bits = ''.join(DEC_CODES[c] for c in syms)
    pad_len = (-len(bits)) % 5
    pad = draw(st.text(alphabet='01', min_size=pad_len, max_size=pad_len))
    bits += pad
    chars = []
    for i in range(0, len(bits), 5):
        chars.append(ALPHABET[int(bits[i:i + 5], 2)])
    return _finalize(''.join(chars))


@st.composite
def _line_random(draw):
    s = draw(st.text(alphabet=''.join(ALPHABET), min_size=1, max_size=200))
    return _finalize(s)


@st.composite
def _line_qnvu_heavy(draw):
    # Repeated patterns that decode to target chars
    base = draw(st.sampled_from(["T'PJ.HA", "T'", "T'PJ", "?D-C'KOPUA"]))
    k = draw(st.integers(min_value=1, max_value=25))
    return _finalize(base * k)


@st.composite
def _input(draw):
    m = draw(st.integers(min_value=1, max_value=6))
    lines = draw(st.lists(
        st.one_of(_line_from_symbols(), _line_from_symbols(), _line_random(), _line_qnvu_heavy()),
        min_size=m, max_size=m))
    return '\n'.join(lines) + '\n'


def inputs():
    return _input()

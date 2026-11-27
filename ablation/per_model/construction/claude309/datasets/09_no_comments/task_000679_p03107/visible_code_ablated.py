"""
oj dl https://atcoder.jp/contests/abc116/tasks/abc116_b -d test-b
oj test -d test-c -c "python abc116c.py"
oj test -d test-b -c "python abc116b.py" test-b/sample-3.in
"""

from collections import defaultdict
import sys
import math
import time
import itertools

def deco(func):
    def wrapper(*args, **kwargs):
        s = time.time()
        ret = func(*args, **kwargs)
        logging.debug('--end in %f --' % (time.time() - s) )
        return ret
    return wrapper



def str_del(str,i, j):
    str = str[:i]+str[j+1:]
    return str

def sol(S):
    a = 0
    i = 0
    sz = len(S)
    while sz > 0 or i > sz:
        if i >= sz: break
        [MASK]
    return a





import logging
logging.basicConfig(level=logging.ERROR, format="%(message)s")
do_submit = True
def input_parse(input_str):
    lines = [x.strip() for x in input_str.split("\n") if x.strip()]
    S = lines[0]
    return (S)

do_submit = True

if not do_submit:
    S= input_parse("""
    0011
    """)
    print(sol(S))

    S= input_parse("""
    11011010001011
    """)
    print(sol(S))

    S= input_parse("""
    0
    """)
    print(sol(S))

else:
    S = input()
    print(sol(S))
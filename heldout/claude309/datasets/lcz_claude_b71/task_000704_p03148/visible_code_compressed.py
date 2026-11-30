#-*- coding: utf-8 -*-
"""
oj dl https://atcoder.jp/contests/abc116/tasks/abc116_d -d test-d
oj test -d test-d -c "python abc116d.py"
oj test -d test-d -c "python abc116d.py" test-d/sample-3.in
"""

from collections import defaultdict
import sys
import time

# ... 









 
def sol(n, k, S):
    logging.debug("S:%s" % S)
    S.sort(key=lambda x: x[1], reverse=True)
    Sa = S[0:k]
    x = len(set([t for (t, d) in Sa]))
    maxi = sati(Sa)
    [MASK]

    return maxi
 

    # ... 

#logging.basicConfig(level=logging.DEBUG, format="%(message)s")
logging.basicConfig(level=logging.ERROR, format="%(message)s")
do_submit = True

#do_submit = False


def input_parse(input_str):

    # ... 

    for i in range(n):
        t, d = parsed_lines[i+1]
        S.append((t, d))
    return (n, k, S)
 


if not do_submit:

    # ... 
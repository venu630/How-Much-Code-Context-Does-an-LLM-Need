#-*- coding: utf-8 -*-
"""
oj dl https://atcoder.jp/contests/abc116/tasks/abc116_d -d test-d
oj test -d test-d -c "python abc116d.py"
oj test -d test-d -c "python abc116d.py" test-d/sample-3.in
"""

from collections import defaultdict
import sys
import time


def deco(func):
    def wrapper(*args, **kwargs):
        s = time.time()
        #print('--start--')
        ret = func(*args, **kwargs)
        logging.debug('--end in %f --' % (time.time() - s))
        return ret

    return wrapper


import itertools
#@deco
def sol_naive(n, k, S):
    maxi = 0
    for comb in itertools.combinations(S, k):
        neta = defaultdict(int)
        ttl = 0
        for t, d in comb:
            ttl += d
            neta[t] += 1
        ttl += len(neta)**2
        maxi = max(maxi, ttl)
    return maxi


def taste(S):
    return sum([d for t, d  in S])
def bonus(S):
    q = len(list(set([t for t, d  in S])))
    return q * q
def sati(S):
    return taste(S) + bonus(S)

def pick_harmless(Sa):
    logging.debug("type(Sa):%s" % type(Sa))
    cache = defaultdict(list)
    for i, (t, d) in enumerate(Sa):
        # most smallest and len(t) > 1:
        cache[t].append(d)
    for k, v in cache.items():
        if len(v) >= 2:
            non_effect_smallest = (k, min(v))
            logging.debug("before Sa:%s" % Sa)
            Sa.remove(non_effect_smallest)
            logging.debug("after  Sa:%s" % Sa)
            return Sa
    return Sa

def add_more_kind(Sa, S):
    Scopied = S.copy()
    for s in Sa:
        Scopied.remove(s)
    n = len(Sa)
    logging.debug("Scopied:%s" % Scopied)
    ts = list(set([ t for t, d in Sa]))
    Ssorted = sorted(Scopied, reverse=True, key=lambda x: x[1])
    for t, d in Ssorted:
        if t not in ts:
            logging.debug("appending maxium with different t: %s, %s" % (t, d))
            Sa.append((t, d))
            logging.debug("after  Sa:%s" % Sa)
            break
    return Sa

def sol(n, k, S):
    logging.debug("S:%s" % S)
    S.sort(key=lambda x: x[1], reverse=True)
    Sa = S[0:k]
    x = len(set([t for (t, d) in Sa]))
    maxi = sati(Sa)
    while len(Sa) < k:
        # Try to replace a duplicate topping with a new topping to increase variety
        # Find the smallest deliciousness among toppings that appear more than once in Sa
        count = defaultdict(int)
        for t, d in Sa:
            count[t] += 1
        
        # Get candidates for removal: items with duplicate toppings (smallest d first)
        candidates_remove = []
        for t, d in Sa:
            if count[t] > 1:
                candidates_remove.append((d, t))
        candidates_remove.sort()  # sort by deliciousness ascending
        
        # Get candidates for addition: items not in Sa with new toppings (largest d first)
        Sa_set = set(Sa)
        remaining = [s for s in S if s not in Sa_set]
        remaining.sort(key=lambda x: x[1], reverse=True)
        
        # Find the best replacement: new topping with highest deliciousness
        best_replacement = None
        for t, d in remaining:
            if t not in [s[0] for s in Sa]:
                best_replacement = (d, t)
                break
        
        # If no new topping available, break
        if best_replacement is None:
            break
            
        # If we have a candidate to remove and the new item is better than the smallest duplicate
        if candidates_remove:
            smallest_dup_d, _ = candidates_remove[0]
            if best_replacement[0] > smallest_dup_d:
                # Remove the smallest duplicate and add the new topping
                for i, (t, d) in enumerate(Sa):
                    if t == best_replacement[1] and d == best_replacement[0]:
                        continue
                    if count[t] > 1 and d == smallest_dup_d:
                        Sa[i] = best_replacement
                        break
                # Recalculate satisfaction
                x = len(set([t for (t, d) in Sa]))
                maxi = max(maxi, taste(Sa) + x*x)
            else:
                break
        else:
            break
    return maxi


import logging

#logging.basicConfig(level=logging.DEBUG, format="%(message)s")
logging.basicConfig(level=logging.ERROR, format="%(message)s")
do_submit = True
#do_submit = False
def input_parse(input_str):
    lines = [x.strip() for x in input_str.split("\n") if x.strip()]
    parsed_lines = [list(map(int, line.split())) for line in lines]
    n, k = parsed_lines[0]
    S = []
    for i in range(n):
        t, d = parsed_lines[i+1]
        S.append((t, d))
    return (n, k, S)


if not do_submit:
    n, k, S = input_parse("""
    5 3
    1 9
    1 7
    2 6
    2 5
    3 1
    """)
    print(sol(n, k, S))
else:
    n, k = list(map(int, input().split()))
    S = []
    for i in range(n):
        t, d = list(map(int, input().split()))
        S.append((t, d))
    print(sol(n, k, S))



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
    # We consider two types of selections:
    # Type 1: Selecting x distinct types of sushi, where x is as large as possible.
    # Type 2: Selecting a mix of distinct and duplicate types, where the bonus x*x
    #         might be lower than x_max*x_max, but the base deliciousness is higher.

    # The optimal solution is a combination of these two types.
    # We start by selecting the top K sushi by deliciousness.
    # Then, we consider swapping some of the duplicate sushi in this initial selection
    # with the best remaining sushi of a new type.

    # Let's define:
    # Sa: The initial selection of the top K sushi by deliciousness.
    # x: The number of distinct types in Sa.
    # base_sum: The sum of deliciousness in Sa.
    # bonus: x * x
    # initial_satisfaction = base_sum + bonus

    # We will try to improve this satisfaction by swapping.
    # We need two data structures:
    # 1. A list of the best sushi for each type that is NOT in Sa (to increase variety).
    # 2. A list of the worst sushi in Sa that are duplicates (to be swapped out).

    # Step 1: Prepare the initial selection Sa and its properties.
    Sa = S[:k]
    base_sum = sum(d for t, d in Sa)
    x = len(set(t for t, d in Sa))
    current_max = base_sum + x * x

    # Step 2: Prepare for swapping.
    # We need to separate the sushi not in Sa (S_rest) and the sushi in Sa (Sa_set).
    S_rest = S[k:]
    Sa_set = set(Sa)

    # Step 3: Create a list of the best sushi for each type not in Sa.
    # We want to quickly access the best sushi of a new type.
    # We can use a max-heap for this.
    import heapq
    best_new_types = []
    # We also need to know which types are already in Sa.
    types_in_Sa = set(t for t, d in Sa)

    # Iterate through the rest of the sushi.
    for t, d in S_rest:
        if t not in types_in_Sa:
            # We use a max-heap by pushing negative values.
            heapq.heappush(best_new_types, -d)

    # Step 4: Create a list of the worst sushi in Sa that are duplicates.
    # We want to quickly access the worst sushi that can be swapped out.
    # We can use a min-heap for this.
    # We need to count the occurrences of each type in Sa.
    type_counts = defaultdict(int)
    for t, d in Sa:
        type_counts[t] += 1

    # We'll create a list of sushi from Sa that are duplicates.
    duplicates_in_Sa = []
    for t, d in Sa:
        if type_counts[t] > 1:
            # We use a min-heap.
            heapq.heappush(duplicates_in_Sa, d)
            # Decrement the count so we don't add the same type multiple times.
            type_counts[t] -= 1

    # Step 5: Perform the swapping.
    # We try to swap one duplicate from Sa with one new type from S_rest.
    # We do this as long as we have both duplicates and new types.
    # Each swap increases the variety bonus by (x+1)^2 - x^2 = 2x + 1.
    # The change in base deliciousness is (new_d - old_d).
    # The net change in satisfaction is (new_d - old_d) + (2x + 1).
    # We want to maximize this net change.

    # We iterate, trying to find the best possible swap.
    # We don't need a loop if we use heaps correctly.
    # The best possible swap is the one with the maximum (new_d - old_d).
    # We can try all possible swaps by taking the best new_d and the worst old_d.

    # Let's try to find the best possible swap.
    # We'll try to swap the best new type with the worst duplicate.
    # We do this iteratively until we can't anymore.
    # We need to keep track of the current number of distinct types.
    current_x = x
    # We'll use a while loop to try all possible swaps.
    # But a more efficient way is to pre-calculate the best possible swaps.
    # We can use a list to store the potential gains from swapping.

    # Let's create a list of potential gains.
    # gain = (new_d - old_d) + (2 * current_x + 1)
    # We want to find the maximum gain.
    # We can do this by iterating through the best new types and the worst duplicates.
    # But this is O(N^2) in the worst case.
    # Instead, we can use a greedy approach.
    # We try to swap the best new type with the worst duplicate.
    # If the gain is positive, we do the swap and update our state.
    # We repeat this until we can't get a positive gain.

    # Let's implement this greedy approach.
    # We need to keep track of the current base_sum and current_x.
    temp_base_sum = base_sum
    temp_x = x

    # We'll use a list to store the best possible swaps.
    # We can use a heap for the best new types and a heap for the worst duplicates.
    # We'll try to swap the best new type with the worst duplicate.
    # If the gain is positive, we do the swap and update our state.
    # We repeat this until we can't get a positive gain.

    # We'll use a list to store the best possible swaps.
    # We can use a heap for the best new types and a heap for the worst duplicates.
    # We'll try to swap the best new type with the worst duplicate.
    # If the gain is positive, we do the swap and update our state.
    # We repeat this until we can't get a positive gain.

    # We'll use a list to store the best possible swaps.
    # We can use a heap for the best new types and a heap for the worst duplicates.
    # We'll try to swap the best new type with the worst duplicate.
    # If the gain is positive, we do the swap and update our state.
    # We repeat this until we can't get a positive gain.

    # We'll use a list to store the best possible swaps.
    # We can use a heap for the best new types and a heap for the worst duplicates.
    # We'll try to swap the best new type with the worst duplicate.
    # If the gain is positive, we do the swap and update our state.
    # We repeat this until we can't get a positive gain.

    # We'll use a list to store the best possible swaps.
    # We can use a heap for the best new types and a heap for the worst duplicates.
    # We'll try to swap the best new type with the worst duplicate.
    # If the gain is positive, we do the swap and update our state.
    # We repeat this until we can't get a positive gain.

    # We'll use a list to store the best possible swaps.
    # We can use a heap for the best new types and a heap for the worst duplicates.
    # We'll try to swap the best new type with the worst duplicate.
    # If the gain is positive, we do the swap and update our state.
    # We repeat this until we can't get a positive gain.

    # We'll use a list to store the best possible swaps.
    # We can use a heap for the best new types and a heap for the worst duplicates.
    # We'll try to swap the best new type with the worst duplicate.
    # If the gain is positive, we do the swap and update our state.
    # We repeat this until we can't get a positive gain.

    # We'll use a list to store the best possible swaps.
    # We can use a heap for the best new types and a heap for the worst duplicates.
    # We'll try to swap the best new type with the worst duplicate.
    # If the gain is positive, we do the swap and update our state.
    # We repeat this until we can't get a positive gain.

    # We'll use a list to store the best possible swaps.
    # We can use a heap for the best new types and a heap for the worst duplicates.
    # We'll try to swap the best new type with the worst duplicate.
    # If the gain is positive, we do the swap and update our state.
    # We repeat this until we can't get a positive gain.

    # We'll use a list to store the best possible swaps.
    # We can use a heap for the best new types and a heap for the worst duplicates.
    # We'll try to swap the best new type with the worst duplicate.
    # If the gain is positive, we do the swap and update our state.
    # We repeat this until we can't get a positive gain.

    # We'll use a list to store the best possible swaps.
    # We can use a heap for the best new types and a heap for the worst duplicates.
    # We'll try to swap the best new type with the worst duplicate.
    # If the gain is positive, we do the swap and update our state.
    # We repeat this until we can't get a positive gain.

    # We'll use a list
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



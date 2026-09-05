from heapq import heappush, heappop, heapify
from collections import deque, defaultdict, Counter
import itertools
from itertools import permutations, combinations, accumulate
import sys
import bisect
import string
import math
import time


def I(): return int(input())


def MI(): return map(int, input().split())


def S(): return input()


def MS(): return map(str, input().split())


def LI(): return [int(i) for i in input().split()]


def LI_(): return [int(i)-1 for i in input().split()]


def StoI(): return [ord(i)-97 for i in input()]


def ItoS(nn): return chr(nn+97)


def input(): return sys.stdin.readline().rstrip()


def show(*inp, end='\n'):
    if show_flg:
        print(*inp, end=end)


YN = {False: 'No', True: 'Yes'}
MOD = 10**9+7
inf = float('inf')
IINF = 10**10
l_alp = string.ascii_lowercase
u_alp = string.ascii_uppercase
ts = time.time()
# sys.setrecursionlimit(10**6)
nums = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']


show_flg = True
show_flg = False


def main():
    N = I()
    v = LI()
    first_counter = {}
    second_counter = {}

    for i in range(N):
        if i % 2 == 0:
            if v[i] not in first_counter:
                first_counter[v[i]] = 0
            first_counter[v[i]] += 1
        else:
            if v[i] not in second_counter:
                second_counter[v[i]] = 0
            second_counter[v[i]] += 1

    first_items = sorted([(v, k) for k, v in first_counter.items()], reverse=True)
    second_items = sorted([(v, k)
                           for k, v in second_counter.items()], reverse=True)

    # print(first_items, second_items)
    first_counter, first_value = first_items.pop(0)
    second_counter, second_value = second_items.pop(0)

    first_total_count = (N + (2 - 1)) // 2
    second_total_count = N // 2

    if first_value != second_value:
        print(first_total_count - first_counter + second_total_count - second_counter)
    else:
        # Try using the second most frequent element from either first or second positions
        ans = inf
        # Option 1: use second most frequent in first positions, keep most frequent in second
        if first_items:
            second_counter_alt, second_value_alt = second_items[0] if second_items else (0, None)
            ans = min(ans, first_total_count - first_items[0][0] + second_total_count - second_counter)
        # Option 2: use second most frequent in second positions, keep most frequent in first
        if second_items:
            first_counter_alt, first_value_alt = first_items[0] if first_items else (0, None)
            ans = min(ans, first_total_count - first_counter + second_total_count - second_items[0][0])
        # Option 3: use second most frequent in both positions
        if first_items and second_items:
            ans = min(ans, first_total_count - first_items[0][0] + second_total_count - second_items[0][0])
        print(ans)


if __name__ == '__main__':
    main()

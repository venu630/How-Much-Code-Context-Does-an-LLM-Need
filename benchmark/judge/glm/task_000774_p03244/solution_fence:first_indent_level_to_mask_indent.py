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
        # If the most frequent elements in both groups are the same,
        # we need to consider the next most frequent element in one of the groups.
        # We have two options:
        # 1. Use the most frequent element in the first group and the second most frequent in the second group.
        # 2. Use the second most frequent element in the first group and the most frequent in the second group.
        # We choose the option that requires the least replacements.

        # Get the second most frequent element for the first group if it exists, otherwise use a dummy value.
        first_counter2, first_value2 = first_items.pop(0) if first_items else (0, -1)
        # Get the second most frequent element for the second group if it exists, otherwise use a dummy value.
        second_counter2, second_value2 = second_items.pop(0) if second_items else (0, -1)

        # Calculate replacements for option 1: (most from first, second most from second)
        replacements1 = (first_total_count - first_counter) + (second_total_count - second_counter2)
        # Calculate replacements for option 2: (second most from first, most from second)
        replacements2 = (first_total_count - first_counter2) + (second_total_count - second_counter)

        # The answer is the minimum of the two options.
        print(min(replacements1, replacements2))


if __name__ == '__main__':
    main()

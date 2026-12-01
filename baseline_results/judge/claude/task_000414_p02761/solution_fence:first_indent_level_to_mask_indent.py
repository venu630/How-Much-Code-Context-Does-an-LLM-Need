import math
import copy
from copy import deepcopy
import sys
import fractions
# import numpy as np
from functools import reduce
# import statistics
import heapq
import collections
import itertools
sys.setrecursionlimit(100001)

# input = sys.stdin.readline
# sys.setrecursionlimit(10**6)

# ===FUNCTION===

def getInputInt():
    inputNum = int(input())
    return inputNum


def getInputListInt():
    outputData = []
    inputData = input().split()
    outputData = [int(n) for n in inputData]

    return outputData


def getSomeInputInt(n):
    outputDataList = []
    for i in range(n):
        inputData = int(input())
        outputDataList.append(inputData)

    return outputDataList


def getSomeInputListInt(n):
    inputDataList = []
    outputDataList = []
    for i in range(n):
        inputData = input().split()
        inputDataList = [int(n) for n in inputData]
        outputDataList.append(inputDataList)

    return outputDataList


# ===CODE===

n, m = map(int, input().split())

data =[]
for i in range(m):
    tmp = [int(n) for n in input().split()]
    data.append(tmp)

end_flg = False
checker = [-1]*3
for num, val in data:
    if num > n:
        end_flg = True
    if checker[num-1] == -1:
        checker[num-1] = val
    elif checker[num-1] != val:
        end_flg = True
        break

if end_flg:
    print(-1)
    sys.exit()

checker.reverse()
ans = -1
flg_break = False

r_100 = 10
r_10 = 10

if n < 3:
    r_100 = 1
if n < 2:
    r_10 = 1


for i in range(r_100):
    if flg_break:
        break
    for j in range(r_10):
        if flg_break:
            break
        for k in range(10):
            tmp = [k, j, i]
            match = True
            for idx in range(3):
                if checker[idx] != -1 and checker[idx] != tmp[idx]:
                    match = False
                    break
            if match:
                num = i * 100 + j * 10 + k
                num_str = str(num)
                if len(num_str) == n:
                    ans = num
                    flg_break = True
                    break

if ans == 0:
    ans = -1
print(ans)

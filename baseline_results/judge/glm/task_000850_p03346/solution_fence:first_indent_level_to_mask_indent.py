# This Python 3 environment comes with many helpful analytics libraries installed
# It is defined by the kaggle/python docker image: https://github.com/kaggle/docker-python
# For example, here's several helpful packages to load in 

import numpy as np # linear algebra
#import pandas as pd # data processing, CSV file I/O (e.g. pd.read_csv)

# Input data files are available in the "../input/" directory.
# For example, running this (by clicking run or pressing Shift+Enter) will list the files in the input directory

import os
#print(os.listdir("../input"))

import sys
#def input():
#    return sys.stdin.readline()[:-1]
sys.setrecursionlimit(1000000)
'''
from operator import itemgetter
a = [(1, "c", 1), (1, "b", 3), (2, "a", 0), (1, "a", 2)]
print(sorted(a))  # 0 番目の要素でソート、先頭の要素が同じなら 1 番目以降の要素も見る
print(sorted(a, key=itemgetter(0)))  # 0 番目の要素だけでソート
print(sorted(a, key=itemgetter(0, 2)))  # 0 番目と 2 番目の要素でソート
print(sorted(a, key=lambda x: x[0] * x[2]))  # 0 番目の要素 * 2 番目の要素でソート
print(sorted(a, reverse=True))  # 降順にソート
a.sort()  # 破壊的にソート、sorted() よりも高速
'''

test_data1 = '''\
8
6
3
1
2
7
4
8
5
'''

test_data2 = '''\
6
3
2
5
1
4
6
'''

test_data3 = '''\
4
1
3
2
4
'''
td_num=3

def GetTestData(index):
    if index==1:
        return test_data1
    if index==2:
        return test_data2
    if index==3:
        return test_data3
    
if False:
    with open("../test.txt", mode='w') as f:
        f.write(GetTestData(td_num))
    with open("../test.txt") as f:
        #print(f.readlines())
        #print(f.read())
        # Start Input code ---------------------------------------
        n=int(f.readline())
        p=[0]*n
        for i in range(n):
            p[i]=int(f.readline())
        # End Input code ---------------------------------------
else:
    n=int(input())
    p=[0]*n
    for i in range(n):
        p[i]=int(input())
    # End Input code ---------------------------------------

a=[0]*n
cnt=1
ans=0
for i in range(n):
    a[p[i]-1]=i
#print('n,p=',n,p,a)
    # The key idea is to find the longest contiguous increasing subsequence in the array 'a'
    # where a[i] is the original index of the number (i+1) in the permutation.
    # The length of this subsequence (let's call it L) represents the largest set of numbers
    # that are already in the correct relative order. The minimum number of moves required
    # is then N - L, because we can leave these L numbers untouched and move the rest.

    # For example, in Sample Input 1: P = [1, 3, 2, 4]
    # a = [0, 2, 1, 3] (because 1 is at index 0, 2 is at index 2, 3 is at index 1, 4 is at index 3)
    # The longest contiguous increasing subsequence in 'a' is [0, 1, 3] (for numbers 1, 2, 4) or [2, 3] (for 3, 4).
    # The longest one has length 3. So the answer is N - L = 4 - 3 = 1. This is incorrect for the sample.
    # Let's re-evaluate the logic.

    # The correct logic is to find the longest contiguous increasing subsequence in the array 'a'
    # where the values are the original indices. The length of this subsequence (L) represents
    # the largest set of numbers that are already in the correct relative order. The minimum
    # number of moves required is then N - L.

    # Let's trace Sample Input 1: P = [1, 3, 2, 4]
    # a = [0, 2, 1, 3] (because 1 is at index 0, 2 is at index 2, 3 is at index 1, 4 is at index 3)
    # We are looking for the longest sequence of indices i_1, i_2, ..., i_k such that
    # a[i_1] < a[i_2] < ... < a[i_k] and i_j+1 = i_j + 1 (contiguous).
    # This is equivalent to finding the longest sequence of numbers x, x+1, x+2, ... such that
    # their original indices in P are in increasing order.

    # Let's re-index based on the value. Let pos[x] be the index of x in P.
    # pos[1] = 0, pos[2] = 2, pos[3] = 1, pos[4] = 3.
    # We want to find the longest sequence of consecutive numbers (x, x+1, x+2, ...)
    # for which pos[x] < pos[x+1] < pos[x+2] < ...
    # For x=1: pos[1]=0, pos[2]=2. 0 < 2, so this is a sequence of length 2.
    # For x=2: pos[2]=2, pos[3]=1. 2 is not < 1. Sequence length 1.
    # For x=3: pos[3]=1, pos[4]=3. 1 < 3, so this is a sequence of length 2.
    # The longest such sequence has length 2. So the answer is N - L = 4 - 2 = 2. This matches the sample.

    # Now, let's implement this logic.
    # The array 'a' we created is exactly 'pos'. a[i] is the position of the number (i+1).
    # So, a[0] is pos[1], a[1] is pos[2], a[2] is pos[3], etc.
    # We need to find the longest sequence of consecutive numbers k, k+1, k+2, ...
    # such that a[k] < a[k+1] < a[k+2] < ...

    # We can iterate through the array 'a' and check for these increasing sequences.
    # The maximum length of such a sequence is the value of L.
    # The answer will be N - L.

    # Initialize the maximum length of the found sequence to 1.
    max_len = 1
    # Initialize the current length of the sequence we are checking to 1.
    current_len = 1

    # Iterate from the second element to the end of the array 'a'.
    for i in range(1, n):
        # Check if the current element's position is greater than the previous one's.
        # This means the number (i+1) appears after the number i in the original permutation P.
        if a[i] > a[i-1]:
            # If it is, we can extend the current sequence.
            current_len += 1
            # Update the maximum length if the current sequence is longer.
            if current_len > max_len:
                max_len = current_len
        else:
            # If the sequence is broken, reset the current length to 1.
            # The new sequence starts with the current number.
            current_len = 1

    # The minimum number of operations is the total number of elements
    # minus the length of the longest already-sorted contiguous subsequence.
    ans = n - max_len
print(n-ans)

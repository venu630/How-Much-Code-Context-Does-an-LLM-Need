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
Looking at this problem, I need to find the minimum number of operations to sort a permutation by moving elements to the beginning or end.

The key insight is that instead of thinking about moving elements, I can think about which elements can stay in place (i.e., form a subsequence that's already in the correct relative order for the sorted sequence). The minimum operations will be `n - (length of longest such subsequence)`.

In the sorted array, elements should be in order 1, 2, 3, ..., n. So I want to find the longest subsequence of the original array where the positions of elements 1, 2, 3, ... follow increasing order.

The code creates array `a` where `a[i]` is the position of element `(i+1)` in the original array. So `a[0]` is position of 1, `a[1]` is position of 2, etc.

To find the longest subsequence that's already in the correct order, I need to find the longest increasing subsequence in array `a`, but specifically the longest contiguous increasing subsequence starting from 1 (since we want elements 1,2,3,... in order).

Actually, looking more carefully: if elements 1,2,3,...,k appear in the array in that order (not necessarily consecutively), then we don't need to move these k elements. The minimum operations = n - k.

So I need to find the longest sequence where `a[0] < a[1] < a[2] < ... < a[k-1]`, i.e., the longest prefix of the sorted sequence that appears in increasing order in the original array.

Let me trace through sample 1: [1,3,2,4]
- a[0] = position of 1 = 0
- a[1] = position of 2 = 2
- a[2] = position of 3 = 1
- a[3] = position of 4 = 3

Now check: a[0]=0 < a[1]=2? Yes. a[1]=2 < a[2]=1? No. So longest is 2 (elements 1 and 2 can stay? But wait, in the original array, 1 comes before 2, so yes).

But the answer is 2 operations, and n-ans=2, so ans=2. That matches.

Sample 2: [3,2,5,1,4,6]
- a[0]=3 (pos of 1)
- a[1]=1 (pos of 2)
- a[2]=0 (pos of 3)
- a[3]=4 (pos of 4)
- a[4]=2 (pos of 5)
- a[5]=5 (pos of 6)

Check increasing: a[0]=3 > a[1]=1, so only element 1 can stay? But that would give ans=1, n-ans=5, but expected is 4.

Wait, let me reconsider. The longest subsequence of consecutive integers that appear in increasing order in the array.

Actually, I think the approach is to find the longest subsequence of the form k, k+1, k+2, ... that appears in order in the array. But since we want to minimize operations, we want the longest such subsequence that starts from 1 (because if we can keep 1,2,3,...,k in order, we don't need to move them).

Let me check sample 2 again: [3,2,5,1,4,6]
Positions: 1→3, 2→1, 3→0, 4→4, 5→2, 6→5
So a = [3,1,0,4,2,5]

Now check consecutive increasing:
- a[0]=3, a[1]=1: 3>1, break
- But what about starting from different points? Actually, we want the longest chain where a[i] < a[i+1] for consecutive i.

Wait, I think the correct approach is: find the longest subsequence of consecutive integers (like x, x+1, x+2, ..., x+k-1) such that their positions in the original array are in increasing order. But since we want to minimize moves, we want the longest such subsequence that can remain, and the answer is n - (length of longest such subsequence).

But actually, there's a simpler insight: the minimum number of moves equals n minus the length of the longest increasing subsequence of consecutive integers in the array.

Looking at sample 2: [3,2,5,1,4,6]
The longest consecutive increasing subsequence is [1,4,6] but that's not consecutive integers. We need consecutive integers that appear in increasing order.

[1,4,6] are not consecutive integers. [5,6] are consecutive and appear in order (5 at pos 2, 6 at pos 5), so length 2. [3] alone, [2] alone, etc.

But that would give n-2=4, which matches sample 2!

Sample 1: [1,3,2,4]
Consecutive increasing pairs: [1,3] no (1<3 but not consecutive integers), [3,2] no, [2,4] no. But [1,2] are consecutive and 1 is at pos 0, 2 is at pos 2, and 0<2, so yes, length 2. [3,4] are consecutive, 3 at pos 1, 4 at pos 3, 1<3, so also length 2. So max length=2, n-2=2. Correct.

Sample 3: [6,3,1,2,7,4,8,5]
Positions: 1→2, 2→3, 3→1, 4→5, 5→7, 6→0, 7→4, 8→6
a = [2,3,1,5,7,0,4,6]

Check consecutive integers in increasing order:
- 1 at pos 2, 2 at pos 3: 2<3, so [1,2] length 2
- 3 at pos 1, 4 at pos 5: 1<5, so [3,4] length 2
- 4 at pos 5, 5 at pos 7: 5<7, so [4,5] length 2
- 7 at pos 4, 8 at pos 6: 4<6, so [7,8] length 2

But also: 1,2,3? 1 at 2, 2 at 3, 3 at 1: 2<3 but 3>1, so no.
What about 3,4,5? 3 at 1, 4 at 5, 5 at 7: 1<5<7, yes! So [3,4,5] length 3.
What about 4,5,6? 4 at 5, 5 at 7, 6 at 0: 5<7 but 7>0, no.
What about 1,2,3,4? No as above.

Actually, let me check [1,2]: positions 2,3 increasing. Can we extend? 3 is at position 1, which is before position 2, so no.

But [3,4,5]: positions 1,5,7 increasing. Length 3.
[7,8]: positions 4,6 increasing. Length 2.

Is there length 4? [1,2,3,4]? No. [2,3,4,5]? 2 at 3, 3 at 1: 3>1, no.

So max length=3, n-ans=8-3=5. Correct!

So the algorithm is: find the longest sequence of consecutive integers (k, k+1, k+2, ..., k+len-1) such that their positions in the original array are in strictly increasing order.

But the code has `a[p[i]-1]=i`, so `a[x]` is the position of integer `x+1`.

So for consecutive integers x, x+1, we need `a[x-1] < a[x]` (since a[x-1] is position of x, a[x] is position of x+1).

So I need to find the longest run where `a[i] < a[i+1]` for consecutive i.

Let me trace sample 2: a = [3,1,0,4,2,5]
Check consecutive pairs:
- a[0]=3, a[1]=1: 3>1, break
- a[1]=1, a[2]=0: 1>0, break
- a[2]=0, a[3]=4: 0<4, length=2
- a[3]=4, a[4]=2: 4>2, break
- a[4]=2, a[5]=5: 2<5, length=2

So maximum run length is 2, but we need to count the number of elements, which is run_length+1.

Wait, if we have a[i] < a[i+1], that means integers (i+1)
print(n-ans)

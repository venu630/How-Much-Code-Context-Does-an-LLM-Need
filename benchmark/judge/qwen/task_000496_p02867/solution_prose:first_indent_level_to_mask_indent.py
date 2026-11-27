import sys,collections as cl,bisect as bs
sys.setrecursionlimit(100000)
mod = 10**9+7
Max = sys.maxsize
def l(): #intのlist
    return list(map(int,input().split()))
def m(): #複数文字
    return map(int,input().split())
def onem(): #Nとかの取得
    return int(input())
def s(x): #圧縮
    a = []
    aa = x[0]
    su = 1
    for i in range(len(x)-1):
        if aa != x[i+1]:
            a.append([aa,su])
            aa = x[i+1]
            su = 1
        else:
            su += 1
    a.append([aa,su])
    return a
def ss(x): #圧縮
    a = []
    aa = x[0][0]
    su = 1
    for i in range(len(x)-1):
        if aa != x[i+1][0]:
            a.append([aa,su])
            aa = x[i+1][0]
            su = 1
        else:
            su += 1
    a.append([aa,su])
    return a
def jo(x): #listをスペースごとに分ける
    return " ".join(map(str,x))
def max2(x): #他のときもどうように作成可能
    return max(map(max,x))
def In(x,a): #aがリスト(sorted)
    k = bs.bisect_left(a,x)
    if k != len(a) and a[k] ==  x:
        return True
    else:
        return False
"""
def nibu(x,n,r):
    ll = 0
    rr = r
    while True:
        mid = (ll+rr)//2

    if rr == mid:
        return ll
    if (ここに評価入れる):
        rr = mid
    else:
        ll = mid+1
"""

n = onem()

a = l()
b = l()

aaa = []
bb = []
co = 0
for i in range(n):
    if a[i] <= b[i]:
        co += 1
    aaa.append(a[i])
    bb.append([b[i],i,a[i]])

aaa.sort()
bb.sort()
ppp = sorted(bb,key = lambda x:x[2])
aa = s(aaa)
bbb = ss(bb)
kkk = {}
bkb = {}
count = 0
for i in range(len(aa)):
    kkk[aa[i][0]] = [count,count + aa[i][1] - 1]
    count += aa[i][1]

count = 0
for i in range(len(bbb)):
    bkb[bbb[i][0]] = [count,count + bbb[i][1] - 1]
    count += bbb[i][1]

count = 0

ppppp = [1 for i in range(n)]
for i in range(n):
    if ppppp[i]:
        continue
    if aaa[i] <= bb[i][0]:
        ppppp[i] = 0
        count += 1
        continue
    # Find the rightmost position where we can place aaa[i] such that it's <= b value
    # We need to find an index j where bb[j][0] >= aaa[i] and ppppp[bb[j][2]] == 1 (original position not fixed)
    # But simpler approach: check if there exists any position where we can put aaa[i]
    # Since we want to maximize the number of positions where a[i] <= b[i], we try greedy matching
    
    # Actually, the intended logic is to check if we can fix all but at most 1 position with swaps
    # Since we can do at most N-2 swaps, we need at least N-1 positions to satisfy a[i] <= b[i] initially
    # OR we need to check if the multiset of A can be rearranged so that A_i <= B_i for all i
    
    # The missing part should check if there's a valid permutation
    # Standard approach: sort A, sort B, check if A[i] <= B[i] for all i
    # But since we can do swaps, we just need to check if sorted(A) <= sorted(B) element-wise
    
    # However, the code seems to be trying a different approach with counting fixed points
    # Given the context, the missing part should be checking if we can satisfy the condition
    # The key insight: if there are at least n-1 positions where a[i] <= b[i], then we can fix with at most n-2 swaps
    # Otherwise, we need to check if there's a permutation where all positions satisfy a[i] <= b[i]
    
    # Looking at the final check: it checks if count >= n-1 then No, else checks element-wise
    # This suggests the missing part should increment count when a position is "fixable"
    
    # Actually, the standard solution is:
    # 1. Check if sorted(A) <= sorted(B) element-wise -> then Yes
    # 2. Otherwise, check if there are at least n-1 positions where A[i] <= B[i] -> then Yes (because we can fix one position with swaps)
    # 3. Otherwise, No
    
    # The code seems to be trying to count how many positions already satisfy A[i] <= B[i]
    # But the missing part should be checking for the possibility of fixing with swaps
    
    # Given the context and the final logic, the missing part should be:
    # Check if there exists a permutation where A_i <= B_i for all i
    # This is equivalent to: for the sorted arrays, sorted_A[i] <= sorted_B[i] for all i
    
    # But the code already sorts aaa and bb, so let's see:
    # aaa is sorted A
    # bb is list of [b[i], i, a[i]], then sorted (by b[i] since bb.sort() sorts by first element)
    
    # So bb is sorted by B values
    # Then the final loop checks: for i in range(n): if not aaa[i] <= bb[i][0]: print No
    
    # This is the standard check: sorted A <= sorted B element-wise
    
    # But then why the count variable? The count seems to be counting positions where a[i] <= b[i] initially
    # And the condition "if count >= n-1: print No" seems wrong
    
    # Re-examining the problem: we can do at most N-2 swaps
    # This means we can achieve any permutation except those that require exactly N-1 swaps (which would be a single transposition away from identity)
    # Actually, any permutation can be achieved with at most N-1 swaps, so with at most N-2 swaps, we can achieve all permutations except those that are odd permutations requiring exactly N-1 swaps? No, that's not right.
    
    # Actually, the number of swaps needed to achieve a permutation is (n - number of cycles). So with at most N-2 swaps, we can achieve any permutation that has at least 2 cycles.
    # The only permutations we cannot achieve are those that are single cycles of length n (which require n-1 swaps).
    
    # But the problem is simpler: we just need to know if there exists ANY permutation of A such that A_i <= B_i for all i, AND that permutation can be achieved with at most N-2 swaps.
    
    # Since any permutation that is not a single n-cycle can be achieved with at most N-2 swaps, the only case we need to worry about is when the only valid permutation is an n-cycle.
    
    # However, the intended solution is likely:
    # 1. Check if there's any permutation where A_i <= B_i for all i (by sorting A and B and checking A[i] <= B[i])
    # 2. If not, print No
    # 3. If yes, check if there are at least 2 positions where we can "fix" without needing a full cycle
    # Actually, the standard solution for this problem (from known similar problems) is:
    # - Check if sorted(A) <= sorted(B) element-wise. If not, No.
    # - Otherwise, check if there are at least 2 positions where A[i] <= B[i] in the original array. If yes, Yes.
    # - If only 1 position satisfies A[i] <= B[i], then we need to check if we can swap to fix the rest without using N-1 swaps.
    # But actually, if sorted(A) <= sorted(B), then there exists a permutation that works. The only issue is if the only way to achieve it requires N-1 swaps.
    
    # Known similar problem: ABC282 Ex or similar. The solution is:
    # - Check if sorted(A) <= sorted(B) element-wise. If not, No.
    # - Count how many positions i satisfy A[i] <= B[i]. If this count >= 2, then Yes (because we can fix with at most N-2 swaps).
    # - If count == 1, then we need to check if there's another position where we can swap to make it work without using N-1 swaps.
    # Actually, if count >= 1, and sorted(A) <= sorted(B), then we can always do it with at most N-2 swaps except in some special cases.
    
    # Looking at the sample: 
    # Sample 1: A=[1,3,2], B=[1,2,3]. Original positions: 1<=1 (yes), 3<=2 (no), 2<=3 (yes) -> count=2. So count>=2 -> Yes.
    # Sample 2: A=[1,2,3], B=[2,2,2]. sorted(A)=[1,2,3], sorted(B)=[2,2,2]. 1<=2, 2<=2, 3<=2 (no) -> sorted check fails -> No.
    # Sample 3: A=[3,1,2,6,3,4], B=[2,2,8,3,4,3]. sorted(A)=[1,2,3,3,4,6], sorted(B)=[2,2,3,3,4,8]. Check: 1<=2, 2<=2, 3<=3, 3<=3, 4<=4, 6<=8 -> Yes.
    
    # So the main check is sorted(A) <= sorted(B) element-wise.
    # The count variable seems to be counting positions where A[i] <= B[i] in the original array.
    # The condition "if count >= n-1: print No" is suspicious.
    
    # Re-reading the problem: "at most N-2 times". So if we already have all positions satisfying A[i] <= B[i], we need 0 swaps, which is allowed (0 <= N-2 for N>=2).
    # So count == n should be allowed.
    
    # The code has:
    # if count >= n-1:
    #     print("No")
    # else:
    #     for i in range(n):
    #         if not aaa[i] <= bb[i][0]:
    #             print("No")
    #             exit()
    #     print("Yes")
    
    # This logic seems backwards. If count >= n-1, it prints No, but we want to print Yes if count is high.
    
    # Actually, the missing part should be filling ppppp array or something else.
    
    # Let me look at the variables:
    # ppppp = [1 for i in range(n)]  # initialized to 1
    # Then [MASK] is where we should process something
    
    # Given the context, I think the missing part should be checking for each position if it's already satisfied, and marking it.
    # But the code already has a loop before [MASK] that does:
    # for i in range(n):
    #     if a[i] <= b[i]:
    #         co += 1
    # So co is the count of positions where A[i] <= B[i] initially.
    
    # Then ppppp is initialized to all 1s, and [MASK] should be processing something with ppppp.
    
    # Given the final check is "if count >=



if count >= n-1:
    print("No")
else:
    for i in range(n):
        if not aaa[i] <= bb[i][0]:
            print("No")
            exit()
    print("Yes")


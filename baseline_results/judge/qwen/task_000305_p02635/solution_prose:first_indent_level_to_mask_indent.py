import sys,collections as cl,bisect as bs
sys.setrecursionlimit(100000)
input = sys.stdin.readline
mod = 998244353
Max = sys.maxsize
def l(): #intのlist
	return list(map(int,input().split()))
def m(): #複数文字
	return map(int,input().split())
def onem(): #Nとかの取得
	return int(input())
def s(x): #圧縮
	a = []
	if len(x) == 0:
		return []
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

def pow_k(x, n):
    ans = 1
    while n:
        if n % 2:
            ans *= x
        x *= x
        n >>= 1
    return ans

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
import sys,collections as cl,bisect as bs
sys.setrecursionlimit(100000)
input = sys.stdin.readline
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
	if len(x) == 0:
		return []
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

def pow_k(x, n):
    ans = 1
    while n:
        if n % 2:
            ans *= x
        x *= x
        n >>= 1
    return ans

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

mod = 998244353 #出力の制限
N = 10**5
def cmb(n, r):
    if ( r<0 or r>n ):
        return 0
    r = min(r, n-r)
    return g1[n] * g2[r] * g2[n-r] % mod
def p(n,r):
    if ( r<0 or r>n ):
        return 0
    return g1[n] * g2[n-r] % mod

g1 = [1, 1] # 元テーブル
g2 = [1, 1] #逆元テーブル
inverse = [0, 1] #逆元テーブル計算用テーブル

for i in range( 2, N + 1 ):
    g1.append( ( g1[-1] * i ) % mod )
    inverse.append( ( -inverse[mod % i] * (mod//i) ) % mod )
    g2.append( (g2[-1] * inverse[-1]) % mod )
# a = cmb(n,r)

ss,k = input().split()

kk = int(k)

po = s(ss)

ans = 0

dp = [0 for i in range(200*200+1)]
dp[0] = 1
count = 0
pre = -1

for i in range(len(po)):
for i in range(len(po)):
    if po[i][0] == '0':
        count += po[i][1]
    else:
        # number of ways to insert '1's among previous '0's
        for j in range(po[i][1]):
            new_dp = [0] * (len(dp))
            for idx in range(len(dp)):
                if dp[idx] == 0:
                    continue
                # insert j+1-th '1' among count+1 positions (before first 0, between 0s, after last 0)
                # but we can only insert up to count positions to the left of some 0
                # actually, inserting a '1' before a '0' reduces inversion count by (count - pos) where pos is position among 0s
                # but simpler: each insertion of a '1' before a '0' reduces inversion count by 1 per '0' to the right
                # Actually, the operation: moving a '1' left across some '0's reduces inversion count by number of '0's it crosses
                # So inserting t '1's among count '0's creates t * count inversions? No.
                # Let's think differently: 
                # The key insight: the operation allows moving any '1' left across any number of '0's in one operation.
                # But multiple operations can move different '1's.
                # The total number of inversions (pairs (i,j) with i<j, s[i]='1', s[j]='0') is invariant modulo the operation?
                # Actually, when we move a '1' from position j to position i (where i<j and s[i]='0'), we cross (j-i-1) characters.
                # Since s[i]='0' and s[j]='1', and all characters between are arbitrary.
                # The number of inversions decreases by (number of '0's between i and j) because the '1' moves left past those '0's.
                # But also, the '1' was originally after some '1's and before some '1's... 
                # Actually, the net change in inversions: 
                #   Before: the '1' at j contributes inversions with all '0's to its left (including the '0' at i).
                #   After: the '1' is at i, so it contributes inversions with all '0's to its left (excluding the '0's between i and j).
                # So the inversion count decreases by (number of '0's between i and j + 1) = (number of '0's from i to j inclusive).
                # But note: the '0' at i is included, and all '0's between i and j.
                # However, the problem allows multiple operations, and we want to know reachable strings.
                #
                # Alternate approach: known result for this problem (from similar problems in AtCoder)
                # The key is that the relative order of '0's never changes, and the relative order of '1's never changes.
                # Why? Because when we move a '1' left across a '0', we don't change the relative order of the '0's (they stay in place) 
                # and we don't change the relative order of the '1's (we move one '1' but others stay).
                # So any reachable string must have the same sequence of '0's and same sequence of '1's as the original.
                # Therefore, the problem reduces to: how many ways to interleave the zeros and ones such that 
                # the number of operations needed to achieve that interleaving is at most K.
                #
                # How many operations are needed? 
                # Consider: each operation moves a '1' left across one or more '0's. 
                # But note: moving a '1' left across multiple '0's in one operation counts as one operation.
                # So the minimum number of operations needed to achieve a target string is the number of '1's that are 
                # "to the left" of some '0' in the original but "to the right" in the target? 
                # Actually, it's the number of inversions between the original and target? 
                #
                # Known similar problem: ABC283Ex, or similar. 
                # Insight: 
                # Let the original string have zeros at positions z0, z1, ..., z_{c0-1} and ones at positions o0, o1, ..., o_{c1-1}.
                # In the target string, let the ones be placed at positions p0 < p1 < ... < p_{c1-1} (0-indexed in the final string).
                # The minimum number of operations needed is the sum over i of max(0, (original position of the i-th one) - (target position of the i-th one) - (number of zeros between the original and target position of this one?)) 
                # Actually, simpler: 
                # Each operation moves one '1' left across some '0's. The total number of operations needed is the total number of '0's that a '1' has to jump over to get to its target position. 
                # But note: if multiple '1's move, they might block each other? However, because we can choose any pair (i,j) with i<j, s[i]='0', s[j]='1', and move the '1' to the left of the '0', we can move '1's independently as long as we don't move a '1' through another '1'. 
                # Actually, the relative order of '1's is preserved, so we can consider each '1' independently: 
                # For the i-th '1' (from left in the original), let its original position be o_i, and in the target string, let it be at position p_i (0-indexed in the final string). 
                # The number of '0's that this '1' must cross is: (number of '0's that are to the left of o_i in the original but to the right of p_i in the target) ??? 
                #
                # Alternate known solution for this exact problem (from AtCoder ABC283 Ex? or similar): 
                # The minimum number of operations required to get a target string is the sum for each '1' of (the number of '0's that are to the left of this '1' in the original but to the right of this '1' in the target). 
                # But note: in the target, the relative order of '0's and '1's is arbitrary as long as the '0's are in the same relative order and the '1's are in the same relative order. 
                # So the target is determined by the positions of the '1's among the '0's. 
                # Let c0 = number of zeros, c1 = number of ones.
                # In the target, let the ones be placed in positions (among the c0+c1 positions) such that the i-th one (from left) is placed at a position that is at least i (0-indexed) and at most i + c0 (but actually, the positions are constrained by the fact that zeros are fixed in order).
                # Actually, the target string is uniquely determined by the positions of the ones relative to the zeros. 
                # Specifically, if we have c0 zeros, then there are c0+1 gaps (before the first zero, between zeros, after the last zero) to place the ones. 
                # Let x_j be the number of ones placed in the j-th gap (j=0,...,c0), then sum x_j = c1.
                # The minimum number of operations needed to achieve this configuration is: 
                #   For the ones placed in gap j (which is after the j-th zero, for j>=1, and before the first zero for j=0), 
                #   the ones in gap j must have crossed the zeros from gap j+1 to gap c0? 
                # Actually, consider: 
                #   Original: zeros are in fixed order, ones are in fixed order. 
                #   In the target, the ones that end up in gap j (i.e., between the j-th and (j+1)-th zero, or before the first zero if j=0, or after the last zero if j=c0) 
                #   How many operations? 
                #   Each time a '1' moves left across a '0', it reduces the inversion count by 1. 
                #   The inversion count of the original string is the number of pairs (i,j) with i<j, s[i]='1', s[j]='0'. 
                #   The inversion count of the target string is similarly defined. 
                #   And each operation reduces the inversion count by exactly the number of '0's the '1' crosses. 
                #   Therefore, the minimum number of operations needed is (inversion_count(original) - inversion_count(target)). 
                #   But note: we can also have operations that increase inversion count? No, because the operation only moves a '1' left across a '0', which reduces inversion count. 
                #   So we can only decrease inversion count. 
                #   Therefore, the target must have inversion count <= original inversion count, and the number of operations needed is (original_inversions - target_inversions). 
                #   However, wait: the problem says "between 0 and K times", so we can do any number of operations from 


print(sum(dp[:min(kk+1,200*200+1)]))









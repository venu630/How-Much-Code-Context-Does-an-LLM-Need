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
if po[i][0] == '0':
    # For zeros, each existing subsequence can either include or exclude this block of zeros
    # Since zeros don't change the count of '1's, we multiply the count by 2^(count of zeros)
    zeros = po[i][1]
    for j in range(count, -1, -1):
        dp[j] = dp[j] * pow_k(2, zeros) % mod
else:
    # For ones, we need to shift the dp array
    ones = po[i][1]
    # We'll process from high to low to avoid overwriting values we still need
    for j in range(count, -1, -1):
        if dp[j] != 0:
            # For each existing subsequence with j ones, we can choose to include 0,1,...,ones of the current ones
            # But since we want distinct subsequences, and all ones are identical, including any number of these ones
            # gives us new subsequences with j + t ones (t from 1 to ones)
            # However, the standard approach for distinct subsequences with identical characters is:
            # new_dp[j + t] += dp[j] for t in 1..ones, but we also keep the original dp[j] (t=0)
            # But actually, for distinct subsequences, when we have a block of identical characters,
            # the number of ways to choose from this block is (ones + 1) for each existing subsequence
            # However, the standard DP for distinct subsequences uses: dp_new[j] = dp_old[j] * (count + 1)
            # But here we need to separate by number of ones.
            # Better approach: process each character individually, but the compression suggests we want to handle blocks.
            # Actually, the standard solution for distinct subsequences with exactly k ones:
            # Let dp[i][j] = number of distinct subsequences using first i characters with exactly j ones.
            # When we see a '0', dp[i][j] = dp[i-1][j] * 2 (include or not include this zero)
            # When we see a '1', dp[i][j] = dp[i-1][j] + dp[i-1][j-1] (not include or include this one)
            # But with blocks, for a block of '1's of length L:
            # For each j, new_dp[j] = dp[j] + dp[j-1] + ... + dp[j-L] (but only if j>=t for t in 0..L)
            # Actually, for identical '1's, the number of ways to choose t ones from L is C(L, t)
            # So new_dp[j] = sum_{t=0}^{min(L,j)} C(L, t) * dp[j-t]
            # But note: the problem asks for distinct subsequences. Since all '1's are identical, 
            # choosing any t of them gives the same subsequence only if the positions don't matter? 
            # Actually, no: distinct subsequences are defined by the actual characters, not positions.
            # So two subsequences are the same if they have the same sequence of characters.
            # Therefore, for a block of L consecutive '1's, the number of distinct ways to choose 
            # some '1's from this block is L+1 (choose 0,1,...,L ones).
            # However, this is only true if there are no other '1's before or after? 
            # Actually, no: because the relative order matters, but since all are '1's, 
            # choosing any subset of the L ones gives a unique subsequence only in terms of count of ones.
            # But wait: the subsequence is defined by the characters, so two subsequences with the same number of ones 
            # and same zeros in same relative positions are identical. However, if we have multiple blocks of ones 
            # separated by zeros, then the positions matter.
            #
            # The standard solution for this problem is to use DP where:
            # dp[j] = number of distinct subsequences with exactly j ones so far.
            # When we encounter a new character:
            #   if '0': dp[j] = dp[j] * 2 (because we can choose to include or not include this zero, 
            #          and since zeros don't change the count of ones, and all zeros are identical, 
            #          but actually zeros in different positions matter for distinctness? 
            #          However, for distinct subsequences, two subsequences are the same if the string is the same.
            #          So if we have two zeros, the subsequences "0", "0" (from first zero) and "0" (from


print(sum(dp[:min(kk+1,200*200+1)]))










"""

https://atcoder.jp/contests/code-festival-2016-qualc/tasks/codefestival_2016_qualC_e

ページの合計に与える寄与を考えればよい
ある位置iにある数字の与える寄与は
(自分より右にある数字の数)! * 自分より右にあるより小さい数字の数

元からおかれている数字同士に関しての寄与はBITで終わり
元からおかれている数字 & 自由な数字の寄与は
順列の総数 * 自由な数字の中で自分より小さいものの数 * 右にある空欄の数 / 全ての空欄の数 * fac[N-1-i]
順列の総数 * 自由な数字の中で自分より大きいものの数 * 左にある空欄の数 / 全ての空欄の数 * fac[N-1-i]
で求まる

自由同士は、半分になるはずなので
fac[N-1-i] * 右にある0の数 // 2
それより左にあるfacの平均を出す？→avrage
順列の総数 * 自由な数字の中で自分より大きいものの数 * 左にある空欄の数 / 全ての空欄の数 * average

"""

mod = 10**9+7
#逆元
def inverse(a,mod): #aのmodを法にした逆元を返す
    return pow(a,mod-2,mod)

#modのn!と、n!の逆元を格納したリストを返す(拾いもの)
#factorialsには[1, 1!%mod , 2!%mod , 6!%mod… , n!%mod] が入っている
#invsには↑の逆元が入っている

def modfac(n, MOD):
 
    f = 1
    factorials = [1]
    for m in range(1, n + 1):
        f *= m
        f %= MOD
        factorials.append(f)
    inv = pow(f, MOD - 2, MOD)
    invs = [1] * (n + 1)
    invs[n] = inv
    for m in range(n, 1, -1):
        inv *= m
        inv %= MOD
        invs[m - 1] = inv
    return factorials, invs

def modnCr(n,r,mod,fac,inv): #上で求めたfacとinvsを引数に入れるべし(上の関数で与えたnが計算できる最大のnになる)
    return fac[n] * inv[n-r] * inv[r] % mod

def bitadd(a,w,bit): #aにwを加える(1-origin)
 
    x = a
    while x <= (len(bit)-1):
        bit[x] += w
        x += x & (-1 * x)
 
def bitsum(a,bit): #ind 1～aまでの和を求める
 
    ret = 0
    x = a
    while x > 0:
        ret += bit[x]
        x -= x & (-1 * x)
    return ret

import sys
from sys import stdin
N = int(stdin.readline())
a = list(map(int,stdin.readline().split()))

BIT = [0] * (N+1)

fac,inv = modfac(N+10,mod)
zeronum = 0
 
ans1 = 0
RZ = [0] * N
app = [False] * (N+1)
app[0] = True

        # まず、固定されている数字の寄与を計算
        # また、右側の0の数をカウント
        if a[i] != 0:
            # 自分より小さい数字の数をBITから取得
            cnt = bitsum(a[i]-1, BIT)
            # 寄与は (自分より右にある数字の数)! * (自分より右にあるより小さい数字の数)
            # ここで、自分より右にある数字の数 = (i番目より右にある固定された数字の数) + (右にある0の数)
            # しかし、固定された数字の数はBITで管理しているので、bitsum(N, BIT) - bitsum(i, BIT) で求められる
            # しかし、これは後でまとめて計算するので、ここでは cnt * fac[N-1-i] とする
            # なぜなら、右側の0の数はRZ[i]で、固定された数字の数はbitsum(N, BIT) - bitsum(i, BIT) だが、
            # この2つを足したものが右側の数字の総数になる。しかし、この寄与は、
            # (右側の固定された数字の数)! * (自分より右にあるより小さい固定された数字の数) という形になる。
            # これは、固定された数字だけの順列のランクを計算するのに相当する。
            # しかし、問題は0が混ざっている場合なので、この寄与は (右側の固定された数字の数 + 右側の0の数)! / (右側の0の数)! という係数がかかる。
            # これは、C(右側の固定された数字の数 + 右側の0の数, 右側の固定された数字の数) * fac[右側の固定された数字の数] と同じ。
            # しかし、これは非常に複雑になる。別のアプローチを考える。
            # 元の解説にあるように、固定された数字の寄与は、
            # (自分より右にある固定された数字の数)! * (自分より右にあるより小さい固定された数字の数) とする。
            # そして、0の寄与は別に計算する。
            # この寄与は、後で0の数の階乗をかけることで、全ての順列に対する寄与になる。
            ans1 += cnt * fac[N-1-i]
            ans1 %= mod
            # BITに自分自身を追加
            bitadd(a[i], 1, BIT)
        else:
            # 0の場合は、右側の0の数をカウント
            # RZ[i] = i番目より右にある0の数
            # これは、後で自由な数字の寄与を計算するために使う
            # ここでは、RZ[i]を計算する
            # RZ[i] = (N - i - 1) - (bitsum(N, BIT) - bitsum(i, BIT))
            # つまり、i番目より右の総数 - i番目より右の固定された数字の数
            # しかし、これは後で計算できるので、ここでは一旦0とする
            # ここでは、RZ[i]を計算するために、右側の0の数をカウント
            # これは、後でループを逆から回して計算する
            pass

mEX = [0] * (N+1) #数字x以下の数がいくつあるか
for i in range(1,N+1):
    if app[i] == False:
        mEX[i] = mEX[i-1] + 1
    else:
        mEX[i] = mEX[i-1]

ans1 *= fac[zeronum]

ans2 = 0
ans3 = 0
tmpinv = inverse(zeronum,mod)
tmpsum = 0
for i in range(N):
    if a[i] != 0:
        ans2 += fac[zeronum] * mEX[a[i]] * RZ[i] * tmpinv * fac[N-1-i]
        ans2 += fac[zeronum] * (zeronum-mEX[a[i]]) * tmpinv * tmpsum
        ans2 %= mod
    else:
        ans3 += fac[N-1-i] * fac[zeronum] * (RZ[i]-1) * inverse(2,mod)
        tmpsum += fac[N-1-i]

print (ans1 , ans2 , ans3 , fac[zeronum],file=sys.stderr)
print ((ans1 + ans2 + ans3 + fac[zeronum]) % mod)


#!usr/bin/env python3
from collections import defaultdict,deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
def LI(): return [int(x) for x in sys.stdin.readline().split()]
def I(): return int(sys.stdin.readline())
def LS():return [list(x) for x in sys.stdin.readline().split()]
def S(): return list(sys.stdin.readline())[:-1]
def IR(n):
    return [I() for i in range(n)]
def LIR(n):
    return [LI() for i in range(n)]
def SR(n):
    return [S() for i in range(n)]
def LSR(n):
    return [LS() for i in range(n)]

sys.setrecursionlimit(1000000)
mod = 1000000007

#A
def A():
    n = S()
    for i in n:
        if i == "1":
            print(9,end = "")
        else:
            print(1,end = "")
    print()
#B
def B():
    n = I()
    for i in range(n,1000):
        if i%111 == 0:
            print(i)
            quit()
    return

#C
def C():
    return

#D
def D():
    """
     長さ1<<i(0<=i<39)のアームがあると仮定し、大きいほうアームからいける点をプロットしていくと、フラクタルのような図形が描ける。
    最終到達可能点に着目すると、マンハッタン距離が2で割り切れる点どうししか到達できないことが分かる。→mod2が1なら-1を出力。

     構築を考える。まず長さ1のアームがあることから、どちらか片方のみ奇数である必要がある。もしともに偶数、奇数であれば、
    長さ1のアームを追加して、スタート地点を(1,0)とすることで帳尻があう。
     まずx方向のみで考える。xのibit目(右から見て)がたっているとき、…R…、もしくは、…LR…と移動することでibit目を消すことができる。
    すべてのアームを利用する必要があることから、小さいほうから帰納的に、
     ibit目がたっている   → Rを追加
     ibit目がたっていない → 末尾のRを反転し、Rを追加

    とすることですべてのアームを使うことができる。

    例：アームが5本(1,2,4,8,16)のとき
       x = 9(0b01001)を作りたい
       w = [] : xへ到達するモードの指定方法
       右のbitから評価 ()内の数字が現時点の座標
       0bit目がたっている
       →Rを追加              : w = R (1)

       1bit目がたっていない
       →末尾を反転し、Rを追加 : w = LR (1)

       2bit目がたっていない
       →末尾を反転し、Rを追加 : w = LLR (1)

       3bit目がたっている
       →Rを追加              : w = LLRR (9)

       4bit目がたっていない
       →末尾を反転し、Rを追加 : w = LLRLR (9)


     y方向も含めて考える。同じく帰納的に小さいほうから考えていく。
    x,yのibit目が(0,0),(0,1),(1,0),(1,1)の4通りがある。すべてのアームを利用することから、
     i番目が(0,0) → 末尾を反転、(i-1)番目でRを追加したのであれば、Rを追加。Uを追加したのであれば、Uを追加
     i番目が(0,1) → Uを追加
     i番目が(1,0) → Rを追加

    と3つはこのようにすればよいと簡単に導ける。残りの(1,1)の場合を考える。片方の方向にしかアームを使えないため、
    より大きなアームで一方を補う必要がある。1つ以上の連続するビットを消すことができれば、x,yの和が奇数(0bit目が片方のみ立っている)
    であることから実現することができる。[i, j) (i<j)のbitがたっているとき、この和は
     2**i+2**(i+1)+2**(i+2)+…+2**(j-1) = 2**j-2**iと表せる。
    ゆえに連続してbitがたっている区間[i,j)に対し、末尾を反転(-2**i)、
    (i,j)のbitを0に、j番目のbitを1にする(+2**j)という操作をおこなえば良い。
    まとめると、
     i番目が(0,0) → 末尾を反転、(i-1)番目でRを追加したのであれば、Rを追加。Uを追加したのであれば、Uを追加
     i番目が(0,1) → Uを追加
     i番目が(1,0) → Rを追加
     i番目が(1,1) → 末尾を反転、(i-1)番目でRを追加したのであれば、xについてbitがたっている区間[i,j)のbitを0に、j番目のbitを1にする。
                   Uを追加したのであれば、yについてbitがたっている区間[i,j)のbitを0に、j番目のbitを1にする。

    """
    n = I()
    p = LIR(n)
    b = []
    for i in range(n):
        x,y = p[i]
        for j in range(i):
            s,t = p[j]
            if (abs(x-s)+abs(y-t))%2:
                print(-1)
                return
    ans = []
    for i in range(n):
        f = 0
        x,y = p[i]
        if not (x+y)%2:
            x -= 1
            if not ans:
                ans.append(1)
        if x < 0:
            x = -x
            f |= 1
        if y < 0:
            y = -y
            f |= 2
        bx = list(map(int, bin(x)[2:]))
        by = list(map(int, bin(y)[2:]))
        bx = bx[::-1]
        by = by[::-1]
        for _ in range(39-len(bx)):
            bx.append(0)
        for _ in range(39-len(by)):
            by.append(0)
        b.append([bx,by,f])
    for i in range(39):
        ans.append(1<<i)
    v = [[] for i in range(n)]
    for i in range(n):
        x,y,f = b[i]
        if x[0]:
            p = 1
            v[i].append(0)
        else:
            p = 0
            v[i].append(1)
        for j in range(1,39):
            if p:
                if x[j]:
                    if y[j]:
                        v[i][-1] ^= 3
                        k = j + 1
                        while not x[k]:
                            x[k] ^= 1
                            k += 1
                        x[k] = 1
                        v[i].append(1)
                        p = 0
                    else:
                        v[i].append(0)
                else:
                    if y[j]:
                        v[i].append(1)
                        p = 0
                    else:
                        v[i][-1] ^= 3
                        v[i].append(0)
            else:
                if y[j]:
                    if x[j]:
                        v[i][-1] ^= 3
                        k = j+1
                        while y[k]:
                            y[k] ^= 1
                            k += 1
                        y[k] = 1
                        v[i].append(0)
                        p = 1
                    else:
                        v[i].append(1)
                else:
                    if x[j]:
                        v[i].append(0)
                        p = 1
                    else:
                        v[i][-1] ^= 3
                        v[i].append(1)
        for j in range(39):
            if v[i][j] in [0,3]:
                if f&1:
                    v[i][j]^=3
            else:
                if f&2:
                    v[i][j]^=3
    p = ["R","U","D","L"]
    print(len(ans))
    print(*ans)
    for i in v:
        if len(ans) == 40:
            print("R",end = "")
        for j in i:
            print(p[j],end = "")
        print()
    return

#E
def E():
    return

#F
def F():
    return

#G
def G():
    return

#H
def H():
    return

#Solve
if __name__ == "__main__":
    D()

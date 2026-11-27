#####segfunc#####
def segfunc(x, y):
    return (min(x[0],y[0]),min(x[1],y[1]))
#################

#####ide_ele#####
ide_ele = (10**20,10**20)
#################

class SegTree:
    """
    init(init_val, ide_ele): 配列init_valで初期化 O(N)
    update(k, x): k番目の値をxに更新 O(logN)
    query(l, r): 区間[l, r)をsegfuncしたものを返す O(logN)
    """
    def __init__(self, n,segfunc, ide_ele):
        """
        init_val: 配列の初期値
        segfunc: 区間にしたい操作
        ide_ele: 単位元
        n: 要素数
        num: n以上の最小の2のべき乗
        tree: セグメント木(1-index)
        """
        self.segfunc = segfunc
        self.ide_ele = ide_ele
        self.num = 1 << (n - 1).bit_length()
        self.tree = [ide_ele] * 2 * self.num


        # 構築していく
        for i in range(self.num - 1, 0, -1):
            self.tree[i] = self.segfunc(self.tree[2 * i], self.tree[2 * i + 1])

    def update(self, k, x):
        """
        k番目の値をxに更新
        k: index(0-index)
        x: update value
        """
        k += self.num
        self.tree[k] =self.segfunc(self.tree[k],x)
        while k > 1:
            self.tree[k >> 1] = self.segfunc(self.tree[k], self.tree[k ^ 1])
            k >>= 1


    def query(self, l, r):
        """
        [l, r)のsegfuncしたものを得る
        l: index(0-index)
        r: index(0-index)
        """
        res = self.ide_ele

        l += self.num
        r += self.num
        while l < r:
            if l & 1:
                res = self.segfunc(res, self.tree[l])
                l += 1
            if r & 1:
                res = self.segfunc(res, self.tree[r - 1])
            l >>= 1
            r >>= 1
        return res

import random
def main():
    N,Q,A,B=map(int,input().split())
    x=list(map(int,input().split()))

    Sx=[abs(x[0]-A)]
    Sy=[abs(x[0]-B)]
    for i in range(1,Q):
        Sx.append(abs(x[i]-x[i-1]))
        Sy.append(abs(x[i]-x[i-1]))

    for i in range(1,Q):
        Sx[i]+=Sx[i-1]
        Sy[i]+=Sy[i-1]

    rmqx=SegTree(N+1,segfunc,ide_ele)
    rmqy=SegTree(N+1,segfunc,ide_ele)


    dpx=Sx[0]
    dpy=Sy[0]
    test1=Sx[Q-1]
    test2=Sy[Q-1]
    rmqx.update(A,(-A,A))
    rmqy.update(B,(-B,B))
    for i in range(2, Q + 1):
        testx1 = rmqx.query(0, x[i - 1])[-1] + x[i - 1] + Sy[i - 2]
        testx2 = rmqx.query(x[i - 1], N + 1)[1] - x[i - 1] + Sy[i - 2]
        dpx = min(testx2, testx1)
        testy1 = rmqy.query(0, x[i - 1])[0] + x[i - 1] + Sx[i - 2]
        testy2 = rmqy.query(x[i - 1], N + 1)[1] - x[i - 1] + Sx[i - 2]
        dpy = min(testy2, testy1)
        rmqx.update(x[i - 2], (dpy - Sy[i - 1] - x[i - 2], dpy - Sy[i - 1] + x[i - 2]))
        rmqy.update(x[i - 2], (dpx - Sx[i - 1] - x[i - 2], dpx - Sx[i - 1] + x[i - 2]))
        test1 = min(test1, dpx + Sx[Q - 1] - Sx[i - 1])
        test2 = min(test2, dpy + Sy[Q - 1] - Sy[i - 1])
    

    print(min(test1,test2))

if __name__=="__main__":
    main()
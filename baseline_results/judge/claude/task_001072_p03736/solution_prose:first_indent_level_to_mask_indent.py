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
    for i in range(1,Q):
        # Query: minimum cost to move stationary piece to x[i]
        xi = x[i]
        # query left part [0, xi]: cost = xi + min(-p) = xi + res[0]
        res_l = rmqx.query(0, xi+1)
        # query right part [xi, N+1]: cost = -xi + min(p) = -xi + res[1]
        res_r = rmqx.query(xi, N+1)
        new_dpx = min(xi + res_l[0], -xi + res_r[1])
        
        res_l = rmqy.query(0, xi+1)
        res_r = rmqy.query(xi, N+1)
        new_dpy = min(xi + res_l[0], -xi + res_r[1])
        
        # Update segment trees: stationary piece stays at x[i-1]
        # cost for x-path: Sx[i] (piece A's path handles query i, other stays at x[i-1])
        rmqx.update(x[i-1], (Sx[i] - x[i-1], Sx[i] + x[i-1]))
        rmqy.update(x[i-1], (Sy[i] - x[i-1], Sy[i] + x[i-1]))
        
        test1 = min(test1, new_dpx + abs(xi - x[i-1]) if i < Q else new_dpx)
        test2 = min(test2, new_dpy)
        
        # Update test1 and test2 for final answer
        test1 = Sx[Q-1]  # reset - actually keep running min
    

    print(min(test1,test2))

if __name__=="__main__":
    main()

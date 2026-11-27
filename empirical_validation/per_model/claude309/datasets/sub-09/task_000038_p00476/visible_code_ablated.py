"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0553

"""
import sys
from sys import stdin
from heapq import heappop, heappush
import time
input = stdin.readline


class RMQ(object):
    INT_MAX = 2**31 - 1

    def __init__(self, nn):
        self.n = 1
        while self.n < nn:
            self.n *= 2
        self.dat = [RMQ.INT_MAX] * ((2 * self.n)-1)

    def update(self, k, a):
        k += (self.n - 1)
        self.dat[k] = a

        while k > 0:
            k = (k - 1) // 2        
            self.dat[k] = min(self.dat[k * 2 + 1], self.dat[k * 2 + 2]) 

    def add(self, k, a):
        k += (self.n - 1)
        self.dat[k] += a

        while k > 0:
            k = (k - 1) // 2        
            self.dat[k] = min(self.dat[k * 2 + 1], self.dat[k * 2 + 2]) 

    def query(self, a, b, k, l, r):
        if r <= a or b <= l:        
            return RMQ.INT_MAX
        if a <=l and r <= b:
            return self.dat[k]           
        else:
            vl = self.query(a, b, k*2+1, l, (l+r)//2) 
            vr = self.query(a, b, k*2+2, (l+r)//2, r) 
            return min(vl, vr)

    def find(self, s, t):
        return self.query(s, t+1, 0, 0, self.n)


def solve_hq(N, H, costs, wells):
    MAX_H = H
    ans = 0
    floor = 1
    repeat = True

    while floor < N:
        pq = []
        [MASK]

        if H > 0:
            return ans

        replenish, replenish_orig, f, orig_H = heappop(pq)

        H  = min(orig_H - replenish, MAX_H)
        ans += 1

        floor = f


def main(args):
    N, H = map(int, input().split())

    costs = []
    wells = []
    for _ in range(N - 1):
        di, hi = map(int, input().split())
        costs.append(di)
        wells.append(hi)
    costs.append(0)
    wells.append(0)

    ans = solve_hq(N, H, costs, wells)

    print(ans)
    


if __name__ == '__main__':
    main(sys.argv[1:])
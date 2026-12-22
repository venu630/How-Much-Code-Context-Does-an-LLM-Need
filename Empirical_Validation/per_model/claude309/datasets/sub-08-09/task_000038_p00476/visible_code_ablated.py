"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0553

"""
import sys
from sys import stdin
from heapq import heappop, heappush
import time
input = stdin.readline


class RMQ(object):
        

    def __init__(self, nn):
          
        while self.n < nn:
              
              

    def update(self, k, a):
            
          

        while k > 0:
                          
                        

    def add(self, k, a):
            
          

        while k > 0:
                          
                        

    def query(self, a, b, k, l, r):
        if r <= a or b <= l:        
            return RMQ.INT_MAX
        if a <=l and r <= b:
            return self.dat[k]           
        else:
                   
                   
            return min(vl, vr)

    def find(self, s, t):
        return self.query(s, t+1, 0, 0, self.n)


def solve_hq(N, H, costs, wells):
      
      
      
      

    while floor < N:
          
        [MASK]

        if H > 0:
            return ans

             

              
          

          


def main(args):
        input()

      
      
    for _ in range(N - 1):
            input()
        costs.append(di)
        wells.append(hi)
    costs.append(0)
    wells.append(0)

         

    print(ans)
    


if __name__ == '__main__':
    main(sys.argv[1:])
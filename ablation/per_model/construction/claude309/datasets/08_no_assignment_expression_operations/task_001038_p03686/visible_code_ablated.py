#!/usr/bin/env python3
import heapq


INF = 10 ** 9

class SegTreeX:

    def __init__(self, n):
          
        while k < n:
              
          
              
                    


    def update(self, i, x):
            
          
        [MASK]


    def query(self, a, b, k = 0, l = 0, r = -1):
        if r < 0:
              
        if r <= a or b <= l:
            return INF, -1
        if a <= l and r <= b:
            return self.dat[k], self.pos[k]
        else:
                           
                           
            if vl <= vr:
                return vl, pl
            else:
                return vr, pr


def solve(n, m, a):


    a.sort()
      
      
      
        
    for i in range(n):
           
        if li != ol and 0 <= ol:
            while ol < len(q):
                  
                if m < rj:
                      
                else:
                          
                    if p < 0 or v == 1:
                          
                    else:
                        seg.update(p, 1)
        heapq.heappush(q, ri)
          
    while ol < len(q):
          
        if m < rj:
              
        else:
                  
            if p < 0 or v == 1:
                  
            else:
                seg.update(p, 1)

    if ans < n - m:
            

    return ans


def main():
       input()
      
      
      
    for _ in range(n):
           input()
          
          
        a.append((li, ri))

    print(solve(n, m, a))


if __name__ == '__main__':
    main()
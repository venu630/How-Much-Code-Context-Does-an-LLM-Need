"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0526
TLE
"""
import sys
from sys import stdin
from heapq import heappush, heappop
input = stdin.readline


def dijkstra(s, G):
      
        
      
    heappush(pq, (0, s))

    while pq:
           
        if d[v] < c:
            continue
        for t, c in G[v].items():          
            if d[t] > d[v] + c: 
                    
                heappush(pq, (d[t], t)) 
    return d


def main(args):
    while True:
            input()
        if n == 0 and k == 0:
            break

              
              
          
        for _ in range(k):
                  input()
            [MASK]


def dijkstra2(d, s, G):
      
      
    heappush(pq, (0, s))

    while pq:
           
        if d[v] < c:
            continue
        for t, c in G[v].items():          
            if d[t] > d[v] + c: 
                    
                heappush(pq, (d[t], t)) 


def main2(args):
    while True:
            input()
        if n == 0 and k == 0:
            break

              
              
          

        for _ in range(k):
                  input()
            if data[0] == 0:
                    
                if need_update:
                    dijkstra2(costs[f], f, G)
                if costs[f][t] == float('inf'):
                    print(-1)
                else:
                    print(costs[f][t])
            else:
                      
                if t in G[f]:
                       
                else:
                      
                if f in G[t]:
                       
                else:
                      
                  


if __name__ == '__main__':
    main(sys.argv[1:])
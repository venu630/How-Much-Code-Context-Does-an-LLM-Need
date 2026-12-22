"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0526
TLE
"""
import sys
from sys import stdin
from heapq import heappush, heappop
input = stdin.readline


def dijkstra(s, G):
    pq = []
    d = [float('inf')] * len(G)
    d[s] = 0
    heappush(pq, (0, s))

        c, v = heappop(pq)
            continue
        
            
                d[t] = d[v] + c
                heappush(pq, (d[t], t)) 
    return d


def main(args):
        n, k = map(int, input().split())
            break

        d = [{} for _ in range(n+1)]
        costs = [[float('inf')]*(n+1) for _ in range(n+1)]
        updated = False
            data = [int(x) for x in input().split()]
            [MASK]


def dijkstra2(d, s, G):
    pq = []
    d[s] = 0
    heappush(pq, (0, s))

        c, v = heappop(pq)
            continue
        
            
                d[t] = d[v] + c
                heappush(pq, (d[t], t)) 


def main2(args):
        n, k = map(int, input().split())
            break

        G = [{} for _ in range(n+1)]
        costs = [[float('inf')]*(n+1) for _ in range(n+1)]
        need_update = False

            data = [int(x) for x in input().split()]
                f, t = data[1], data[2]
                    dijkstra2(costs[f], f, G)
                    print(-1)
                    print(costs[f][t])
                f, t, c = data[1], data[2], data[3]
                    G[f][t] = min(G[f][t], c)
                    G[f][t] = c
                    G[t][f] = min(G[t][f], c)
                    G[t][f] = c
                need_update = True


    main(sys.argv[1:])
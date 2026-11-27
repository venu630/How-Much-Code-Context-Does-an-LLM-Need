#!usr/bin/env python3
from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
def LI(): return list(map(int, sys.stdin.readline().split()))
def I(): return int(sys.stdin.readline())
def LS():return list(map(list, sys.stdin.readline().split()))
def S(): return list(sys.stdin.readline())[:-1]
def IR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = I()
    return l
def LIR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = LI()
    return l
def SR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = S()
    return l
def LSR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = LS()
    return l
sys.setrecursionlimit(1000000)
mod = 1000000007

#A
def A():
    return

#B
def B():
    return

#C
def C():
    return

#D
def D():
    return

#E
def E():
    d = [(1,0),(-1,0),(0,1),(0,-1)]
    h,w = LI()
    s = SR(h)
    # Check if the pattern can be formed by painting 2x1 or 1x2 black rectangles
    # Key insight: Each operation paints exactly 2 adjacent cells black.
    # So the total number of black cells must be even.
    # Also, we need to check connectivity constraints - but actually the necessary and sufficient condition is:
    # - All black cells must be connected in pairs (but since we can overlap operations, the main constraint is parity)
    # However, looking at sample 2: checkerboard pattern has odd number of black cells (13 in 5x5) -> impossible
    # But sample 1 has 7 black cells (odd) -> wait, that contradicts.
    
    # Let me recount sample 1:
    # .#. -> 1 black
    # ### -> 3 black
    # .#. -> 1 black
    # Total = 5 (odd)
    # But operations paint 2 cells each, so total black cells painted = 2*k, but some cells might be painted multiple times.
    # Since painting black twice is same as once (stays black), the final black cells are exactly those painted odd number of times.
    # So the set of black cells must be expressible as symmetric difference of edges (each operation is an edge).
    # This is equivalent to: the black cells form a subgraph where every connected component has even size? No.
    
    # Actually, this is equivalent to: the black cells must be exactly the vertices covered by some set of edges (each edge = operation).
    # In graph theory terms: we have a grid graph, and we want to know if a given subset of vertices can be expressed as the symmetric difference of edges.
    # But since each edge contributes 2 vertices, the parity condition is: the number of black vertices must be even? 
    # But sample 1 has 5 black cells (odd) and is possible -> contradiction.
    
    # Wait, re-read problem: "paint those squares black" - if already black, remains black. So operations are additive (OR), not XOR.
    # So we can paint the same cell multiple times, but it only matters if it's painted at least once.
    # So the question is: can we cover all black cells with a set of adjacent pairs (edges), where a cell can be covered multiple times but must be covered at least once if it's black.
    # This is equivalent to: does there exist a set of edges such that every black cell is incident to at least one edge in the set, and white cells are incident to no edges in the set? 
    # No, because white cells could be incident to edges but if both endpoints are black, it's ok, but if one is white and one black, then the white cell would become black -> not allowed.
    
    # Important: when we paint two adjacent squares black, if one of them is white, it becomes black (bad if it should stay white). So we can only paint pairs where both squares should be black in the final picture.
    # Therefore, every operation must be on two adjacent black squares in the final picture.
    # So the set of black squares must be such that we can cover all black squares with edges (each edge connects two adjacent black squares), and every black square is covered by at least one edge.
    # But note: a black square could be covered by multiple edges, and we can use edges multiple times (but redundant).
    # So the condition is: the subgraph induced by black squares must have no isolated vertices? Not exactly: because we can use edges that are not in the induced subgraph? No, because if two black squares are not adjacent, we can't paint them together.
    
    # Actually, the operations are only on adjacent pairs (in the grid), so to paint a black square, it must be adjacent to at least one other black square (so that we can include it in an operation with that neighbor). 
    # Exception: if there's only one black square, it's impossible (since we need to paint two at a time).
    
    # But look at sample 1: the center black square (2,2) is adjacent to 4 black squares, corner black squares are adjacent to center. So no isolated black squares.
    # Sample 2: checkerboard pattern - each black square is surrounded by white squares, so no two black squares are adjacent -> impossible.
    
    # However, what about a single black square? Impossible. Two adjacent black squares: possible (one operation). Two diagonal black squares: impossible (no edge between them).
    
    # So the condition is: every black square must have at least one black neighbor (i.e., no isolated black squares in the black subgraph). 
    # But is that sufficient? Consider three black squares in a line: 
    # ### 
    # We can do: paint (1,1)-(1,2), then (1,2)-(1,3). So yes.
    
    # However, what about a single black square? -> no black neighbor -> impossible.
    # What about two black squares that are adjacent? -> each has at least one black neighbor -> possible.
    # What about four black squares in a 2x2 block? -> each has neighbors -> possible.
    
    # But consider: 
    # ##
    # ##
    # All have neighbors -> possible.
    
    # However, is the condition "no isolated black squares" sufficient? 
    # Consider: 
    # #.#
    # ###
    # #.#
    # The corner black squares each have only one black neighbor (the center), and center has four. So no isolated -> possible (as in sample 1).
    
    # But what about a black square that is isolated in the sense that all its neighbors are white? Then impossible.
    
    # Therefore, algorithm:
    # For each black cell (i,j), check if at least one of its 4 neighbors is also black.
    # If any black cell has no black neighbor, output "No".
    # Otherwise, output "Yes".
    
    # Let's test with sample 2:
    # 5x5 checkerboard: 
    # #.#.# -> row0: black at 0,2,4 -> each has white neighbors horizontally, and vertically: row1 is .#.#. so above row0[0] is row1[0]='.' -> no black neighbor -> isolated -> No. Correct.
    
    # Sample 3: we can assume it's designed to have no isolated black cells.
    
    # However, wait: what about a single black cell? -> isolated -> No. Correct.
    # Two black cells diagonally: each has no black neighbor -> No. Correct.
    
    # But consider: 
    # ##
    # .#
    # Black cells: (0,0), (0,1), (1,1). 
    # (0,0): neighbor (0,1) is black -> ok.
    # (0,1): neighbors (0,0) and (1,1) -> ok.
    # (1,1): neighbor (0,1) -> ok.
    # So condition holds. 
    # Can we do it? 
    # Operation1: (0,0)-(0,1) -> paints (0,0) and (0,1)
    # Operation2: (0,1)-(1,1) -> paints (0,1) [already black] and (1,1) -> done. Yes.
    
    # Therefore, the condition is necessary and sufficient.
    
    # Implementation:
    black_cells = []
    for i in range(h):
        for j in range(w):
            if s[i][j] == '#':
                black_cells.append((i, j))
    
    # If no black cells, then it's achievable (do nothing) -> Yes.
    if not black_cells:
        print("Yes")
        return
    
    for (i, j) in black_cells:
        has_black_neighbor = False
        for di, dj in d:
            ni, nj = i + di, j + dj
            if 0 <= ni < h and 0 <= nj < w and s[ni][nj] == '#':
                has_black_neighbor = True
                break
        if not has_black_neighbor:
            print("No")
            return
    
    print("Yes")
    print("Yes")
    return

#F
def F():
    a,b,c,X,Y = LI()
    ans = float("inf")
    for z in range(300001):
        if z%2 == 0:
            m = c*z
            x = z//2
            y = z//2
            m += a*max(0,X-x)
            m += b*max(0,Y-y)
            if m < ans:
                ans = m
    print(ans)
    return

#G
def G():
    n = I()
    x = LI()
    f = [(i,x[i]) for i in range(n)]
    f.sort(key = lambda x:x[1])
    g = [(f[i][0],i) for i in range(n)]
    g.sort(key = lambda x:x[0])
    for i in range(n):
        if g[i][1] < n//2:
            print(f[n//2][1])
        else:
            print(f[n//2-1][1])
    return

#H
def H():
    return

#I
def I_():
    return

#J
def J():
    return

#Solve
if __name__ == "__main__":
    E()

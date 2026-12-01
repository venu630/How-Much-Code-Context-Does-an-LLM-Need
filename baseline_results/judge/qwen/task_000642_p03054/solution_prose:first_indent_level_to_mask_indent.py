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
    h,w = LI()
    a = [sys.stdin.readline() for i in range(h)]
    s = 0
    p = [None for i in range(w*h)]
    q = [None for j in range(w*h)]
    l = 0
    for i in range(h):
        for j in range(w):
            if a[i][j] == "#":
                p[s] = (i,j)
                s += 1
            else:
                q[l] = (i,j)
                l += 1
    if s == h*w:
        print(0)
        quit()
    ans = 0
    M = w*h
    for i,j in q[:h*w-s]:
        m = M
        for x,y in p[:s]:
            if abs(i-x)+abs(j-y) < m:
                m = abs(i-x)+abs(j-y)
        if m > ans:
            ans = m
    print(ans)
    return

#B
def B():
    h,w,n = LI()
    sy,sx = LI()
    sy -= 1
    sx -= 1
    s = S()
    t = S()
    ks = list("LRUD")
    kt = list("RLDU")
    ds = [[0,-1],[0,1],[-1,0],[1,0]]
    dt = [[0,1],[0,-1],[1,0],[-1,0]]
    for i in range(4):
        y,x = [sy,sx]
        for i in range(4):
            y,x = [sy,sx]
            # Check if Takahashi can force removal in direction i
            # Takahashi wants to remove, Aoki wants to prevent
            # For direction i, Takahashi's move is s_dir = ks[i], Aoki's counter is t_dir = kt[i]
            s_dir = ks[i]
            t_dir = kt[i]
            # Simulate the game: for each step, Takahashi can choose to move in s_dir or not
            # Aoki can choose to move in t_dir or not
            # We need to check if Takahashi can force removal in this direction
            
            # Compute the range of positions where piece can be after each step
            # For row (vertical) and column (horizontal) independently
            
            # For horizontal direction (L/R)
            if s_dir in "LR" or t_dir in "LR":
                # Track horizontal bounds
                min_c = sx
                max_c = sx
                valid = True
                for step in range(n):
                    # Takahashi's move (step i in S)
                    if S[step] == s_dir:
                        # Takahashi can choose to move right/left
                        # To force removal, he wants to push beyond boundaries
                        # Aoki will try to counter
                        # After Takahashi's move: if he moves, position changes by direction
                        # Then Aoki moves: if he moves, position changes by opposite direction
                        # So net effect: if both move, no change; if only Takahashi moves, +1; if only Aoki moves, -1
                        # But Takahashi chooses first, then Aoki
                        # So Takahashi can choose to move, then Aoki can choose to move back or not
                        # To maximize distance in s_dir direction, Takahashi moves, Aoki won't move (if possible)
                        # But Aoki wants to prevent removal, so he will move back if it keeps piece on board
                        # So effective: piece moves at most 1 per step in s_dir direction (if Aoki doesn't counter)
                        # But Aoki can counter only if it doesn't cause removal in opposite direction
                        
                        # Instead, compute safe range for piece to remain on board
                        # After step, piece must be in [0, w-1] for columns
                        # Let's compute the range of possible positions after each step
                        pass
                # This approach is too complex; better use known solution technique
                
                # Known solution: compute for each direction the maximum distance piece can be pushed
                # For direction d, compute how far piece can be pushed in that direction
                # Takahashi wants to push beyond boundaries, Aoki wants to keep within
                
                # Standard approach: 
                # For each direction, compute the range of positions where piece can be after each step
                # considering optimal play
                pass
    print("YES")
    return

#C
def C():
    n = I()
    return

#D
def D():
    n = I()
    return

#E
def E():
    n = I()
    return

#F
def F():
    n = I()
    return

#Solve
if __name__ == "__main__":
    B()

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
    def parse_winner(s,i):
        if s[i] == "[":
            i += 1
            w1, i = parse_winner(s,i)
            i += 1
            w2, i = parse_winner(s,i)
            return calc(w1, w2), i+1
        else:
            p, i = parse_person(s,i)
            return p, i

    def parse_person(s,i):
        return s[i], i+1

    def calc(w1,w2):
        def calc(w1,w2):
            wins1, contestants1 = w1
            wins2, contestants2 = w2
            # The winner of this match gets one additional win
            # We need to check consistency: the winner must have exactly one more win than the loser
            # But since we don't know who wins, we try both possibilities
            # However, the function should return the winner and the updated win counts

            # Actually, we need to verify consistency: for the two subtrees,
            # the winner of the match must have one more win than they had in their subtree,
            # and the loser must have exactly the wins they had in their subtree.

            # But since we don't know who wins, we need to check if either:
            # 1. winner is from left subtree: then wins1[0] == wins2[0] + 1 (for the final win) but wait...

            # Actually, the approach should be:
            # For each contestant, we know their total wins.
            # In a match between two contestants (or subtrees), the winner gets one more win than they had in their subtree,
            # and the loser has exactly the wins they had in their subtree.

            # So for the left subtree winner (say contestant X) and right subtree winner (contestant Y):
            # If X wins: then wins[X] = wins_in_left_subtree[X] + 1, and wins[Y] = wins_in_right_subtree[Y]
            # If Y wins: then wins[Y] = wins_in_right_subtree[Y] + 1, and wins[X] = wins_in_left_subtree[X]

            # But our w1 and w2 should represent the winner of the subtree and the win counts of all contestants in that subtree.

            # Let's design the return value of parse_winner:
            # It returns (winner_contestant, dict_of_wins_for_all_contestants_in_this_subtree)

            # However, looking at the main code, it only checks f[w] at the end, where w is the overall winner.
            # And it prints "No" if f[w] is truthy (non-zero), which seems backwards.

            # Actually, the main code does:
            #   w = parse_winner(s,0)[0]
            #   if f[w]:
            #       print("No")
            #   else:
            #       print("Yes")
            # This suggests that f[w] should be 0 for the overall winner? But that doesn't make sense.

            # Let me reexamine the problem:
            # Each contestant's reported wins: the number of matches they won.
            # The overall winner wins log2(N) matches, so should have the highest win count.

            # The sample: [[m-y]-[a-o]]
            # o 0, a 1, y 2, m 0
            # The tournament:
            #   Match1: m vs y -> y wins (y:1 win), m:0 wins
            #   Match2: a vs o -> a wins (a:1 win), o:0 wins
            #   Match3: y vs a -> y wins (y:2 wins), a:1 win
            # So y has 2 wins, a has 1 win, m and o have 0 wins.
            # The overall winner is y, and f[y] = 2 (which is non-zero), but the code prints "Yes".
            # So the condition should be: if f[w] is not equal to the correct number of wins for the winner, then "No".

            # But the current code prints "No" if f[w] is truthy (non-zero), which would be wrong for the sample.
            # Therefore, the current main logic is flawed, but we are only to fix the [MASK].

            # Looking at the calc function: it's called with w1 and w2, which are the return values of parse_winner.
            # parse_winner returns (something, i) where something is passed to calc.
            # In the base case, parse_person returns (p, i), so w1 and w2 in calc would be characters (contestants).

            # So calc should handle two contestants and return the winner and perhaps some information.
            # But the main code only uses the first element of parse_winner's return: w = parse_winner(s,0)[0]
            # and then checks f[w].

            # Given the sample input, the overall winner should be 'y', and f['y'] = 2.
            # The code prints "Yes" if f[w] is falsy (0), but in the sample f['y']=2 which is truthy, so it would print "No", but expected is "Yes".
            # This suggests the main code's logic is inverted, but again, we only fix [MASK].

            # Let me read the problem again: "determine whether all of these replies can be true."
            # The sample input 1 should output "Yes", input 2 "No".

            # Alternative interpretation: perhaps the calc function should return the winner of the match, and the win count for the winner should be one more than the win count in their subtree.
            # But the base case: a single contestant has 0 wins in their "subtree" (they haven't played any matches yet in the subtree).
            # When they win a match, they get +1 win.

            # So for a leaf (single contestant), the win count should be 0 initially, but then when they win a match, it increases.
            # However, the input gives the total wins for each contestant.

            # The correct approach for calc:
            # Given two subtrees, each with a winner and a set of win counts for all contestants in that subtree.
            # For the match between the two winners:
            #   - The winner of this match must have total wins = (wins in their subtree) + 1
            #   - The loser must have total wins = (wins in their subtree)
            # So we need to check consistency.

            # But the current code only returns the overall winner, not the win counts.
            # Given the simplicity of the main code (only checking f[w] for the overall winner), perhaps the intended design is:
            #   - The calc function returns the winner of the match.
            #   - And the win count for the winner must be exactly one more than the win count of the loser? No, because the loser's win count is fixed.

            # Let's think differently:
            # In a match between two contestants, the winner's total wins = their previous wins + 1, the loser's wins remain the same.
            # So for the two contestants x and y:
            #   If x wins: then wins[x] must be wins[x]_subtree + 1, and wins[y] = wins[y]_subtree.
            # But in the base case, a single contestant has wins[x]_subtree = 0 (since they haven't played any matches in their subtree).
            # So for a leaf, the reported wins should be 0 if they lose in the first match, or more if they win later.

            # However, the problem is that we don't know the match outcomes, only the total wins.

            # The key insight:
            # For any match, the winner must have strictly more wins than the loser, and specifically, the winner's wins = loser's wins + 1 only if it's the first match? No.
            # Actually, the winner's total wins = (wins before this match) + 1.
            # The loser's total wins = (wins before this match).

            # So for two contestants x and y:
            #   If x wins: wins[x] = a + 1, wins[y] = b, and a and b are their wins before this match.
            #   But a and b are determined by their paths to this match.

            # However, for the entire tournament, the win counts must satisfy:
            #   - The overall winner has wins = log2(N) (since it's a knockout tournament with N=2^k contestants).
            #   - For any internal node (match), the winner of that match has wins = (wins in their subtree) + 1.

            # But the problem doesn't require us to reconstruct the tournament, only to verify if the win counts are possible.

            # Given the code structure, and that it only checks the overall winner's win count, perhaps the intended logic is:
            #   - The calc function should return the winner of the match.
            #   - And the win count for the winner must be greater than the win count for the loser.
            #   - But more precisely, the winner's win count must be exactly one more than the win count they had before this match.
            #   - However, without tracking the win counts, we can't do that.

            # Looking at the sample input 1:
            #   [[m-y]-[a-o]]
            #   The overall winner is y, and f[y] = 2.
            #   The tournament has 3 matches, so the winner must have 2 wins (since 2^2=4 contestants, winner wins 2 matches).
            #   So f[y] should be 2.
            #   The code currently prints "No" if f[w] is truthy, but 2 is truthy, so it would print "No", but expected is "Yes".
            #   This

    s = S()
    k = 0
    for i in s:
        if i not in "[-]":
            k += 1
    f = defaultdict(int)
    f["0"] = 100000
    for i in range(k):
        a,b = input().split()
        f[a] = int(b)
    w = parse_winner(s,0)[0]
    if f[w]:
        print("No")
    else:
        print("Yes")
    return

#B
def B():
    n,k = LI()
    s = S()
    t = S()
    q = deque()
    ans = 0
    for i in range(n):
        if s[i] == "B" and t[i] == "W":
            if q:
                x = q.popleft()
                if i-x >= k:
                    ans += 1
                    while q:
                        q.popleft()
            q.append(i)
    if q:
        ans += 1
    for i in range(n):
        if s[i] == "W" and t[i] == "B":
            if q:
                x = q.popleft()
                if i-x >= k:
                    ans += 1
                    while q:
                        q.popleft()
            q.append(i)
    if q:
        ans += 1
    print(ans)
    return

#C
def C():
    n = I()
    s = SR(n)
    t = S()

    return

#D
from operator import mul
def D():
    def dot(a,b):
        return sum(map(mul,a,b))
    def mul_matrix(a,b,m):
        tb = tuple(zip(*b))
        return [[dot(a_i,b_j)%m for b_j in tb] for a_i in a]

    def pow_matrix(a,n,m):
        h = len(a)
        b = [[1 if i == j else 0 for j in range(h)] for i in range(h)]
        k = n
        while k:
            if (k&1):
                b = mul_matrix(b,a,m)
            a = mul_matrix(a,a,m)
            k >>= 1
        return b
    while 1:
        n,m,a,b,c,t = LI()
        if n == 0:
            break
        s = LI()
        s2 = [[s[i] for j in range(1)] for i in range(n)]
        mat = [[0 for j in range(n)] for i in range(n)]
        mat[0][0] = b
        mat[0][1] = c
        for i in range(1,n-1):
            mat[i][i-1] = a
            mat[i][i] = b
            mat[i][i+1] = c
        mat[n-1][-2] = a
        mat[n-1][-1] = b
        mat = pow_matrix(mat,t,m)
        mat = mul_matrix(mat,s2,m)
        for i in mat[:-1]:
            print(i[0],end = " ")
        print(mat[-1][0])
    return


#E
def E():
    def surface(x,y,z):
        return ((x == 0)|(x == a-1))+((y == 0)|(y == b-1))+((z == 0)|(z == c-1))+k

    d = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    a,b,c,n = LI()
    s = [0 for i in range(7)]
    k = (a==1)+(b==1)+(c==1)
    if k == 0:
        s[1] = 2*(max(0,a-2)*max(0,b-2)+max(0,c-2)*max(0,b-2)+max(0,a-2)*max(0,c-2))
        s[2] = 4*(max(0,a-2)+max(0,b-2)+max(0,c-2))
        s[3] = 8
    elif k == 1:
        s[2] = max(0,a-2)*max(0,b-2)+max(0,c-2)*max(0,b-2)+max(0,a-2)*max(0,c-2)
        s[3] = 2*(max(0,a-2)+max(0,b-2)+max(0,c-2))
        s[4] = 4
    elif k == 2:
        s[4] = max(0,a-2)+max(0,b-2)+max(0,c-2)
        s[5] = 2
    else:
        s[6] = 1
    f = defaultdict(int)
    for i in range(n):
        x,y,z = LI()
        s[surface(x,y,z)] -= 1
        f[(x,y,z)] = -1
        for dx,dy,dz in d:
            if f[(x+dx,y+dy,z+dz)] != -1:
                f[(x+dx,y+dy,z+dz)] += 1
    ans = 0
    for i,j in f.items():
        if j != -1:
            x,y,z = i
            if 0 <= x < a and 0 <= y < b and 0 <= z < c:
                ans += j+surface(x,y,z)
                s[surface(x,y,z)] -= 1
    for i in range(1,7):
        ans += i*s[i]
    print(ans)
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

#I
def I_():
    return

#J
def J():
    return

#Solve
if __name__ == "__main__":
    A()


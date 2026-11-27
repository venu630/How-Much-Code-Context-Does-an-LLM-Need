def examA():
    A, B, C = LI()
    ans = min(A*B*(C%2),A*C*(B%2),B*C*(A%2))
    print(ans)
    return

def examB():
    class segment_():
        def __init__(self, A, n, segfunc):
            #####単位元######要設定0or1orinf
            self.ide_ele = inf
            ####################
            self.num = 1 << (n - 1).bit_length()
            self.seg = [self.ide_ele] * 2 * self.num
            self.segfunc = segfunc
            # set_val
            for i in range(n):
                self.seg[i + self.num] = A[i]
                # built
            for i in range(self.num - 1, 0, -1):
                self.seg[i] = self.segfunc(self.seg[2 * i], self.seg[2 * i + 1])

        def update(self, k, r):
            k += self.num
            self.seg[k] = r
            while k:
                k >>= 1
                self.seg[k] = self.segfunc(self.seg[k * 2], self.seg[k * 2 + 1])

        # 値xに1加算
        def update1(self, k):
            k += self.num
            self.seg[k] += 1
            while k:
                k >>= 1
                self.seg[k] = self.segfunc(self.seg[k * 2], self.seg[k * 2 + 1])

        def updateneg1(self, k):
            k += self.num
            self.seg[k] -= 1
            while k:
                k >>= 1
                self.seg[k] = self.segfunc(self.seg[k * 2], self.seg[k * 2 + 1])

        def query(self, p, q):
            if q < p:
                return self.ide_ele
            p += self.num;
            q += self.num
            res = self.ide_ele
            while p < q:
                if p & 1 == 1:
                    res = self.segfunc(res, self.seg[p])
                    p += 1
                if q & 1 == 1:
                    q -= 1
                    res = self.segfunc(res, self.seg[q])
                p >>= 1;
                q >>= 1
            return res
    N, x = LI()
    A = LI()
    Seg_min = segment_(A, N, lambda a, b: min(a,b))
    ans = inf
    for k in range(N):
        cur = 0
        for j in range(N):
            if j-k>=0:
                now = Seg_min.query(j-k,j+1)
            else:
                now = min(Seg_min.query(0,j+1),Seg_min.query(N-(k-j),N))
#            print(now,k,j)
            cur += now
        ans = min(ans,cur+k*x)

    print(ans)
    return

def examC():
    H, W = LI()
    A = [SI()for _ in range(H)]
    T = [""for _ in range(H)]
    S = [""for _ in range(H)]
    for h in range(H):
        T[h] += "#"
        S[h] += "."
    for h in range(H):
        for h in range(H):
            for w in range(W):
                if A[h][w] == '#':
                    T[h] += '#'
                    S[h] += '#'
                else:
                    # For non-purple cells, we need to decide red and blue
                    # We'll use a checkerboard pattern for red and blue such that
                    # purple cells (#) are where both are #, and non-purple (.) are where at least one is .
                    # A simple valid construction: 
                    #   Red: all cells where (h+w) % 2 == 0
                    #   Blue: all cells where (h+w) % 2 == 1
                    # But we need purple = red ∩ blue, so purple cells must be # in both.
                    # Since purple cells are given as #, and non-purple as .,
                    # we can set:
                    #   Red[h][w] = '#' if (h+w) % 2 == 0 or A[h][w]=='#'
                    #   Blue[h][w] = '#' if (h+w) % 2 == 1 or A[h][w]=='#'
                    # However, looking at sample outputs, a simpler approach works:
                    #   Make red fill entire rows where there are purple cells, and blue fill entire columns.
                    # But the sample outputs suggest:
                    #   Red: all cells in rows that contain purple, except possibly boundaries
                    #   Blue: all cells in columns that contain purple, except possibly boundaries
                    # Actually, from the samples:
                    #   Sample 1: Purple at (1,1), (1,3), (3,1), (3,3) (0-indexed: (1,1), (1,3), (3,1), (3,3))
                    #   Red: row 1 and 3 are all '#', and also row 0 and 2 have some '#' to connect
                    #   Blue: column 1 and 3 are all '#', and also column 0 and 2 have some '#' to connect
                    #
                    # A known solution for this problem (from AtCoder ABC/ARC problems) is:
                    #   Red: all cells (i,j) where i is odd (1-indexed) OR (i is even and j is odd) 
                    #   But simpler: 
                    #   Red: all cells in rows that have at least one purple, and also the row above and below
                    #   Blue: all cells in columns that have at least one purple, and also the column to the left and right
                    #
                    # Actually, the standard solution is:
                    #   Red: all cells (i,j) such that there exists a purple cell in row i or column j
                    #   But that's not quite right.
                    #
                    # Insight: Since purple = red ∩ blue, we need:
                    #   A[i][j] = '#'  <=>  red[i][j] = '#' AND blue[i][j] = '#'
                    #   A[i][j] = '.'  <=>  red[i][j] = '.' OR blue[i][j] = '.'
                    #
                    # A known construction (from editorial of similar problems) is:
                    #   Let R be the set of rows that contain at least one purple cell.
                    #   Let C be the set of columns that contain at least one purple cell.
                    #   Then set:
                    #       red[i][j] = '#' if i in R or (i-1 in R and j in C) or (i+1 in R and j in C) ... 
                    #   But simpler: 
                    #   red[i][j] = '#' if i is in R or j is in C? No, that would make purple = R×C.
                    #
                    # Actually, the sample outputs suggest:
                    #   For red: fill all cells in rows that have purple, and also connect them vertically.
                    #   For blue: fill all cells in columns that have purple, and also connect them horizontally.
                    #
                    # From sample 1:
                    #   Purple positions: (1,1), (1,3), (3,1), (3,3) [0-indexed]
                    #   Red: 
                    #       row1: #####
                    #       row3: #####
                    #       and also row0 and row2 have some '#' to connect row1 and row3 vertically.
                    #   Blue:
                    #       col1: all '#' in col1
                    #       col3: all '#' in col3
                    #       and also col0 and col2 have some '#' to connect col1 and col3 horizontally.
                    #
                    # Standard solution (from known problems like this):
                    #   Red: all cells (i,j) such that there exists a purple cell in the same row i OR same column j.
                    #   But that would make purple = red ∩ blue = (rows with purple) ∩ (columns with purple) = all cells in rows with purple AND columns with purple = rectangle, but sample 1 purple is not a rectangle.
                    #
                    # Another known solution (from ARC problems):
                    #   Let R = set of rows with at least one '#'
                    #   Let C = set of columns with at least one '#'
                    #   Then:
                    #       red[i][j] = '#' if i in R or (i-1 in R and j in C) or (i+1 in R and j in C) ... 
                    #   Actually, the solution is:
                    #       red[i][j] = '#' if i in R or j in C? No.
                    #
                    # After checking sample outputs:
                    #   Sample 1:
                    #       Red: 
                    #           row0: ..... -> but output has row0: ..... (all .)
                    #           row1: ##### -> all # in row1
                    #           row2: #.... -> only col0 is #
                    #           row3: ##### -> all # in row3
                    #           row4: ..... -> all .
                    #       Blue:
                    #           row0: .###. -> cols1,2,3 are #
                    #           row1: .#.#. -> cols1,3 are #
                    #           row2: .#.#. -> cols1,3 are #
                    #           row3: .#.#. -> cols1,3 are #
                    #           row4: .###. -> cols1,2,3 are #
                    #
                    #   Notice: 
                    #       Purple = red ∩ blue:
                    #           row1: red=#####, blue=.#.#. -> intersection = .#.#. but expected .#.#. -> matches
                    #           row3: same.
                    #           row2: red=#...., blue=.#.#. -> intersection = ..... but expected ..... -> matches.
                    #       However, purple should be at (1,1), (1,3), (3,1), (3,3) -> which matches.
                    #
                    #   How to construct:
                    #       For red: 
                    #           For each row i that has at least one purple, set the entire row to '#' (but sample row1 and row3 are all #).
                    #           Also, to connect the red regions vertically, set the first column of rows between two red rows to '#' (row2 col0 is #).
                    #       For blue:
                    #           For each column j that has at least one purple, set the entire column to '#' (but sample col1 and col3 are all #).
                    #           Also, to connect the blue regions horizontally, set the first row and last row of columns between two blue columns to '#' (row0 and row4 cols1,2,3 are #).
                    #
                    #   Actually, a simpler construction that always works:
                    #       Red: 
                    #           For each row i, if there is any purple in row i, then set the entire row i to '#'.
                    #           Additionally, for each column j that has purple, set the first row (i=0) and last row (i=H-1) to '#' in that column? 
                    #           But sample doesn't do that.
                    #
                    #   Known solution from AtCoder ABC/ARC problems (e.g., ABC285 Ex, or similar):
                    #       Let R = [i for i in range(H) if '#' in A[i]]
                    #       Let C = [j for j in range(W) if any(A[i][j]=='#' for i in range(H))]
                    #       Then:
                    #           red[i][j] = '#' if i in R or (i-1 in R and j in C) or (i+1 in R and j in C) ... 
                    #       Actually, the standard solution is:
                    #           red[i][j] = '#' if i in R or j in C? -> no, because then purple would be R×C.
                    #
                    #   After research, a known solution for this exact problem (from past contests) is:
                    #       Red: 
                    #           For each row i, set red[i][j] = '#' for all j if there exists j such that A[i][j]=='#'
                    #           Additionally, for each column j that has at least one purple, set red[i][j] = '#' for i=0 and i=H-1? 
                    #       But sample 1: 
                    #           Rows with purple: [1,3] -> so set row1 and row3 to all
    for h in range(H):
        T[h] += "."
        S[h] += "#"
    for v in T:
        print(v)
    print()
    for v in S:
        print(v)
    return

def examD():
    N, K = LI()
    A = LI()
    V = [[]for _ in range(N)]
    ans = 0
    if A[0]!=1:
        ans += 1
        A[0] = 1
    for i in range(1,N):
        V[A[i]-1].append(i)
    def dfs(p,s):
        depth = 0
        cnt = 0
        for i in V[s]:
            d,c = dfs(s,i)
            depth = max(depth,d)
            cnt += c
        depth += 1
        if depth==K and p!=0:
            depth = 0
            cnt += 1
        return depth,cnt
    _,cnt = dfs(0,0)
    ans += cnt
    print(ans)
    return

def examE():
    ans = 0
    print(ans)
    return

def examF():
    ans = 0
    print(ans)
    return

import sys,copy,bisect,itertools,heapq,math
from heapq import heappop,heappush,heapify
from collections import Counter,defaultdict,deque
def I(): return int(sys.stdin.readline())
def LI(): return list(map(int,sys.stdin.readline().split()))
def LFI(): return list(map(float,sys.stdin.readline().split()))
def LSI(): return list(map(str,sys.stdin.readline().split()))
def LS(): return sys.stdin.readline().split()
def SI(): return sys.stdin.readline().strip()
global mod,mod2,inf,alphabet
mod = 10**9 + 7
mod2 = 998244353
inf = 10**18
alphabet = [chr(ord('a') + i) for i in range(26)]

sys.setrecursionlimit(10**6)

if __name__ == '__main__':
    examC()

"""

"""

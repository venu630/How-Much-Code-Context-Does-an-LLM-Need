from collections import deque
from string import ascii_lowercase, ascii_uppercase, digits
import sys
readline = sys.stdin.readline
write = sys.stdout.write

D = [
    (1, 5, 2, 3, 0, 4), # 'U'
    (3, 1, 0, 5, 4, 2), # 'R'
    (4, 0, 2, 3, 5, 1), # 'D'
    (2, 1, 5, 0, 4, 3), # 'L'
]
p_dice = (0, 0, 0, 1, 1, 2, 2, 3)*3

ss = digits + ascii_uppercase + ascii_lowercase
L = len(ss)

# ... 




 
def solve():

    H, W = map(int, readline().split())
    S = [readline().strip() for i in range(H)]
 

    DA, DG = dice_graph()
    dd = ((0, -1), (1, 0), (0, 1), (-1, 0))
 

    DS = []
    used = [[0]*W for i in range(H)]
    for i in range(H):
        for j in range(W):
            if S[i][j] == '.' or used[i][j]:
                continue
            D = [0]*6
            que = deque([(j, i, 0)])
            used[i][j] = 1
            [MASK]

            if D.count(L) != 3:
                continue
            for e in enumerate_dice(D):

    # ... 


    def dfs(i, used, used_c, state):

    # ... 

                            break
                    else:
                        if state[p] != d[-b+k]:
                            break
                else:

    # ... 
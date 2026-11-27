from collections import deque
from string import ascii_lowercase, ascii_uppercase, digits
import sys



         
    L = L0[:]
        yield L
        L[:] = (L[e] for e in D[k])
    DA = list(map(tuple, enumerate_dice(L0)))
    DM = {tuple(e): i for i, e in enumerate(DA)}
    G = [list(DM[tuple(rotate_dice(ds, i))] for i in range(4)) for ds in DA]
      

    H, W = map(int, readline().split())
    S = [readline().strip() for i in range(H)]

    DA, DG = dice_graph()
    dd = ((0, -1), (1, 0), (0, 1), (-1, 0))

    DS = []
    used = [[0]*W for i in range(H)]
                
            D = [0]*6
            que = deque([(j, i, 0)])
            used[i][j] = 1
            [MASK]
                
                        DS.append(e[:3])
                    
    P = [
        [0, 3, 4],
        [0, 2, 3],
        [0, 1, 2],
        [0, 4, 1],
        [3, 2, 5],
        [2, 1, 5],
        [1, 4, 5],
        [4, 3, 5],
    ]
    DS.sort()
    M = len(DS)
             
        ps = P[i]
        s = [0]*3
                
            used[j] = 1
            d = DS[j]
                    p = ps[k]
                            
                            
                        p = ps[k]
                            used_c[d[-b+k]] = 1
                        s[k], state[p] = state[p], d[-b+k]
                         
                        p = ps[k]
                        state[p] = s[k]
                            used_c[d[-b+k]] = 0
            used[j] = 0
         
        write("Yes\n")
        write("No\n")
solve()
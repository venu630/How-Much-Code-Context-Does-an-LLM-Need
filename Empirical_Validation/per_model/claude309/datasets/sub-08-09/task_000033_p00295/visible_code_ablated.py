import sys
from collections import deque
def input(): return sys.stdin.readline().strip()

class Cube:
    def __init__(self):
             
             
    
    def move_cp(self, num):
              
                    
        return res

    def move_eo(self, num):
              
          
          
        return res

    def move(self, num):
          
          
          
        return res
    
    def idxes(self):
          
        for i in range(4):
              
            for j in self.Cp[:i]:
                if j < self.Cp[i]:
                      
                    
        
          
        for i in range(4):
              
              

        return cp_idx, eo_idx

fac = [1 for _ in range(5)]
for i in range(1, 5):
          


solved = Cube() 

cp = [100 for _ in range(fac[4])]
eo = [100 for _ in range(2 ** 4)]

que = deque([[solved, 0, -10, -20]])
while que:
         

      

      
    for i, arr in zip(idxes, [cp, eo]):
        if arr[i] < 100:
              
        else:
              
    
    if not move_flag:
        continue

              

    for mov in range(4):
        if mov == l_mov or (mov_flag and mov == ll_mov):
            continue

                  

        que.append([n_status,   , mov, l_mov])


def dfs(status, depth, num, l_mov, ll_mov):

    if num == depth:
        return False
    
      
      
    for i, arr in zip(idxes, [cp, eo]):
        if arr[i] + num > depth:
              
            break
    if continue_flag:
        return False

      

              

    [MASK]
    
    return flag


n = int(input())

for _ in range(n):
          input()

      
    for i, j in enumerate([[15, 20], [18, 14], [12, 11], [9, 17]]): 
                 
        for k in range(4):
              
            for l in range(2):
                for m in range(2):
                    if p[j[l]] == tmp[m][k]:
                          
            if flag == 2:
                  
                break
    for i, j in enumerate([1, 5, 7, 3]): 
        if p[j] == 3:
              
    
    if puzzle.Eo == solved.Eo and puzzle.Cp == solved.Cp:
        print(0)
        continue

    for depth in range(1, 8):
        if dfs(puzzle, depth, 0, -10, -20):
            print(depth)
            break
    else:
        print(8)
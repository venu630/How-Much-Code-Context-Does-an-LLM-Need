import sys
from collections import deque
def input(): return sys.stdin.readline().strip()

class Cube:
    def __init__(self):
        self.Cp = [0, 1, 2, 3]
        self.Eo = [0, 0, 0, 0]
    
    def move_cp(self, num):
        res = [i for i in self.Cp]
        res[num], res[(num + 1) % 4] = res[(num + 1) % 4], res[num]
        return res

    def move_eo(self, num):
        res = [i for i in self.Eo]
        res[num] += 1
        res[num] %= 2
        return res

    def move(self, num):
        res = Cube()
        res.Eo = self.move_eo(num)
        res.Cp = self.move_cp(num)
        return res
    
    def idxes(self):
        cp_idx = 0
        for i in range(4):
            cnt = 0
            for j in self.Cp[:i]:
                if j < self.Cp[i]:
                    cnt += 1
            cp_idx += fac[3 - i] * (self.Cp[i] - cnt)
        
        eo_idx = 0
        for i in range(4):
            eo_idx *= 2
            eo_idx += self.Eo[i]

        return cp_idx, eo_idx

fac = [1 for _ in range(5)]
for i in range(1, 5):
    fac[i] = fac[i - 1] * i


solved = Cube() 

cp = [100 for _ in range(fac[4])]
eo = [100 for _ in range(2 ** 4)]

que = deque([[solved, 0, -10, -20]])
while que:
    status, num, l_mov, ll_mov = que.popleft()

    move_flag = 2

    idxes = status.idxes()
    for i, arr in zip(idxes, [cp, eo]):
        if arr[i] < 100:
            move_flag -= 1
        else:
            arr[i] = num
    
    if not move_flag:
        continue

    mov_flag = True if abs(l_mov - ll_mov) == 2 else False

    for mov in range(4):
        if mov == l_mov or (mov_flag and mov == ll_mov):
            continue

        n_status = status.move(mov)        

        que.append([n_status, num + 1, mov, l_mov])


def dfs(status, depth, num, l_mov, ll_mov):

    if num == depth:
        return False
    
    continue_flag = False
    idxes = status.idxes()
    for i, arr in zip(idxes, [cp, eo]):
        if arr[i] + num > depth:
            continue_flag = True
            break
    if continue_flag:
        return False

    flag = False

    mov_flag = True if abs(l_mov - ll_mov) == 2 else False

    [MASK]
    
    return flag


n = int(input())

for _ in range(n):
    p = [int(i) for i in input().split()]

    puzzle = Cube()
    for i, j in enumerate([[15, 20], [18, 14], [12, 11], [9, 17]]): 
        tmp = [[6, 5, 4, 2], [5, 4, 2, 6]]
        for k in range(4):
            flag = 0
            for l in range(2):
                for m in range(2):
                    if p[j[l]] == tmp[m][k]:
                        flag += 1
            if flag == 2:
                puzzle.Cp[i] = k
                break
    for i, j in enumerate([1, 5, 7, 3]): 
        if p[j] == 3:
            puzzle.Eo[i] = 1
    
    if puzzle.Eo == solved.Eo and puzzle.Cp == solved.Cp:
        print(0)
        continue

    for depth in range(1, 8):
        if dfs(puzzle, depth, 0, -10, -20):
            print(depth)
            break
    else:
        print(8)
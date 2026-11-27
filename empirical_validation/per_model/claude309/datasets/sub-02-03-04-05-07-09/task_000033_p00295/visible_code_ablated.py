import sys
from collections import deque
 sys.stdin.readline()

        self.Cp = [0, 1, 2, 3]
        self.Eo = [0, 0, 0, 0]
    
        res = [i for i in self.Cp]
        res[num], res[(num + 1) % 4] = res[(num + 1) % 4], res[num]
         

        res = [i for i in self.Eo]
        res[num] += 1
        res[num] %= 2
         

        res = Cube()
        res.Eo = self.move_eo(num)
        res.Cp = self.move_cp(num)
         
    
        cp_idx = 0
            cnt = 0
                    cnt += 1
            cp_idx += fac[3 - i] * (self.Cp[i] - cnt)
        
        eo_idx = 0
            eo_idx *= 2
            eo_idx += self.Eo[i]

          

    fac[i] = fac[i - 1] * i





    status, num, l_mov, ll_mov = que.popleft()

    move_flag = 2

    idxes = status.idxes()
            move_flag -= 1
            arr[i] = num
    
        

    mov_flag = True if abs(l_mov - ll_mov) == 2 else False

            

        n_status = status.move(mov)        

        que.append([n_status, num + 1, mov, l_mov])



         
    
    continue_flag = False
    idxes = status.idxes()
            continue_flag = True
            
         

    flag = False

    mov_flag = True if abs(l_mov - ll_mov) == 2 else False

    [MASK]
    
     


  input()

    p = [int(i) for i in input().split()]

    puzzle = Cube()
    
        tmp = [[6, 5, 4, 2], [5, 4, 2, 6]]
            flag = 0
                        flag += 1
                puzzle.Cp[i] = k
                
    
            puzzle.Eo[i] = 1
    
        print(0)
        

            print(depth)
            
        print(8)
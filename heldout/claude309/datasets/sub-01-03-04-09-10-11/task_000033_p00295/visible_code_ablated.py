return sys.stdin.readline().strip()
        self.Cp= [0,1,2,3]
        self.Eo= [0,0,0,0]
        res= [i for i in self.Cp]
        res[num],res[(num+1)%4]=res[(num+1)%4],res[num]
        return res
        res= [i for i in self.Eo]
        res[num]+=1
        res[num]%=2
        return res
        res=Cube()
        res.Eo=self.move_eo(num)
        res.Cp=self.move_cp(num)
        return res
        cp_idx=0
        for i in range(4):
            cnt=0
            for j in self.Cp[:i]:
                    cnt+=1
            cp_idx+=fac[3-i]* (self.Cp[i]-cnt)
        eo_idx=0
        for i in range(4):
            eo_idx*=2
            eo_idx+=self.Eo[i]
        return cp_idx,eo_idx
fac = [1 for _ in range(5)]
for i in range(1, 5):
    fac[i]=fac[i-1]*i
solved = Cube() 
cp = [100 for _ in range(fac[4])]
eo = [100 for _ in range(2 ** 4)]
que = deque([[solved, 0, -10, -20]])
while que:
    status,num,l_mov,ll_mov=que.popleft()
    move_flag=2
    idxes=status.idxes()
    for i, arr in zip(idxes, [cp, eo]):
            move_flag-=1
            arr[i]=num
        continue
    mov_flag=True if abs(l_mov-ll_mov)==2else False
    for mov in range(4):
            continue
        n_status=status.move(mov)
        que.append([n_status,num+1,mov,l_mov])
        return False
    continue_flag=False
    idxes=status.idxes()
    for i, arr in zip(idxes, [cp, eo]):
            continue_flag=True
            break
        return False
    flag=False
    mov_flag=True if abs(l_mov-ll_mov)==2else False
    [MASK]
    return flag
n=int(input())
for _ in range(n):
    p= [int(i)for i in input().split()]
    puzzle=Cube()
    for i, j in enumerate([[15, 20], [18, 14], [12, 11], [9, 17]]): 
        tmp= [[6,5,4,2], [5,4,2,6]]
        for k in range(4):
            flag=0
            for l in range(2):
                for m in range(2):
                        flag+=1
                puzzle.Cp[i]=k
                break
    for i, j in enumerate([1, 5, 7, 3]): 
            puzzle.Eo[i]=1
        print(0)
        continue
    for depth in range(1, 8):
            print(depth)
            break
    else:
        print(8)
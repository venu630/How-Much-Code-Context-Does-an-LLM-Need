    ans=solve()
    if ans is True or ans is False:
        YesNo(ans)
    elif ans is None:
        
    if isinstance(ans, tuple):
        split_print_space(ans)
    else:
        print(ans)
        w,h=iip()
        if (w, h) == (0, 0):
            
        edge= {}
                edge[x,y]= []
            [MASK]
        old_route= {(0,0):True}
        que=deque()
        que.append((0,0,1))
        fin=False
            if not que:
                print(0)
                
            x,y,depth=que.popleft()
                if (x_target, y_target) == (w-1, h-1):
                    print(depth+1)
                    fin=True
                    
                if (x_target, y_target) in old_route:
                    
                old_route[x_target,y_target]=True
                que.append((x_target,y_target,depth+1))
            if fin:
                
    

    d=input().rstrip("\n").split()
    try:
        ret= [int(i)for i in d]
    except:
        ret= [int(i)if i in _NUMINT_ALL else i for i in d]
        if len(ret) == 1 and listed is False:
             
    if len(ret) == 1 and not listed:
         
     

    if isinstance(l, list):
        l=l[0]
    ret= []
        ret.append(iip(listed=listed))
     

    l=len(A)
        m=min(A)
        mx=max(A)
        if m == mx:
             
            if A[i] % m == 0:
                A[i]=m
            else:
                A[i]%=m
    idx=bisect_left(sorted_list,target)
    if idx != len(sorted_list) and sorted_list[idx] == target:
         
    else:
         
    a=random.randint(0,9)
    if a == 9:
        sys.exit()
    time.sleep(_START_TIME+t-time.time())
    sys.exit()

    ret= []
        a,b,c=iip()
        a-=1
        b-=1
        ret[a].append((b,c))
        ret[b].append((a,c))
     

    if isinstance(l, list):
        l.sort(key=lambda x:x[index])
         
    else:
        l=list(l)
          

    d= {}
        if i in d:
            d[i]+=1
        else:
            d[i]=1
     

    if index >= len(l):                      
        if default == "exception":
              
        else:
             
    elif index < 0:
        if default == "exception":
              
        else:
             
    else:
         

    

    if isinstance(startcode, str):
        startcode=ord(startcode)
         input()

    if s:
        print("Yes")
    else:
        print("No")

        print(i)

    ret= []
        a= []
            a.append(i%2)
            i//=2
        ret.append(a)
     

    print(" ".join([str(i) for i in s]))

    print("\n".join([str(i) for i in s]))

    ret= []
            n//=i
            ret.append(i)
        if i > n:
            
    if n != 1:
        ret.append(n)
     

    if n <= 0:
         
    if r == 0:
         
    if r < 0:
         
    if r == 1:
         
    ret=1
        ret*=i
        ret=ret%mod
    bunbo=1
        bunbo*=i
        bunbo=bunbo%mod
    ret= (ret*inv(bunbo,mod))%mod
    if test:
        pass
     

     

    if p == 0:
         
    if p % 2 == 0:
         
    if p % 2 == 1:
         

    l=left
    r=right
    if seido == 1:
        x= (l+r)//2
    else:
        x= (l+r)/2
        if seido == 1:
            x= (l+r)//2
        else:
            x= (l+r)/2
        if func(x) == target:
            if side == "left":
                r=x
            else:
                l=x
        elif func(x) > target:
            r=x
        else:
            l=x
    if side == "left" and func(r) == target:
         
    elif side != "left" and func(l) == target:
         
    elif side == "left":
         
    else:
         

    if not isinstance(list_, list):
        list_=list(list_)
    l=0
    r=len(list_)
    x= (l+r)//2
        x= (l+r)//2
        if list_[x] == target:
             
        elif list_[x] > target:
            r=x
        else:
            l=x
    if side == "left" or list_[x] == target:
         
    else:
         
        self.parent=list(range(maxnum))
        self._size= [1]*maxnum
        self.rank= [0]*maxnum
         
        rank=0
        cur=a
            if self.parent[cur] == cur:
                 
            else:
                self.parent[cur]=self.parent[self.parent[cur]]
                cur=self.parent[cur]
                rank+=1
        ra=self.root(a)
        rb=self.root(b)
        if ra == rb:
             
        self._size[ra]+=self._size[rb]
        self.parent[rb]=ra
         
if __name__ == "__main__":
    main()
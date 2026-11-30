mod = 10 ** 9 + 7
mod2 = 2 ** 61 + 1
input = sys.stdin.readline
_NUMINT_ALL = list(range(10))
_START_TIME = time.time()
INDEX_KETA = 10**12
    ans=solve()
        YesNo(ans)
        return
        split_print_space(ans)
        print(ans)
    while True:
        w,h=iip()
            break
        edge= {}
        for x in range(w):
            for y in range(h):
                edge[x,y]= []
        for i in range(h*2-1):
            [MASK]
        old_route= {(0,0):True}
        que=deque()
        que.append((0,0,1))
        fin=False
        while True:
                print(0)
                break
            x,y,depth=que.popleft()
            for x_target, y_target in edge[x, y]:
                    print(depth+1)
                    fin=True
                    break
                    continue
                old_route[x_target,y_target]=True
                que.append((x_target,y_target,depth+1))
                break
    return-(-a//b)

    d=input().rstrip("\n").split()
    try:
        ret= [int(i)for i in d]
    except:
        ret= [int(i)if i in _NUMINT_ALL else i for i in d]
            return ret[0]
        return ret[0]
    return ret

        l=l[0]
    ret= []
    for i in range(l):
        ret.append(iip(listed=listed))
    return ret

    l=len(A)
    while True:
        m=min(A)
        mx=max(A)
            return m
        for i in range(l):
                A[i]=m
                A[i]%=m
    idx=bisect_left(sorted_list,target)
        return idx
        return False
    a=random.randint(0,9)
        sys.exit()
    time.sleep(_START_TIME+t-time.time())
    sys.exit()

    ret= []
    for i in range(N-1):
        a,b,c=iip()
        a-=1
        b-=1
        ret[a].append((b,c))
        ret[b].append((a,c))
    return ret

        l.sort(key=lambda x:x[index])
        return l
        l=list(l)
        return sorted(l,key=lambda x:x[index])

    d= {}
    for i in l:
            d[i]+=1
            d[i]=1
    return d

    
            raise Exception("".join(["safegetに不正な値 ",index,"が渡されました。配列の長さは",len(l),"です"]))
            return default
            raise Exception("".join(["safegetに不正な値 ",index,"が渡されました。負の値は許可されていません"]))
            return default
        return l[index]

    return"".join(sorted(s))

        startcode=ord(startcode)
    return [ord(i)-startcode for i in input()]

        print("Yes")
        print("No")

    for i in s:
        print(i)

    ret= []
    for i in range(2 ** N):
        a= []
        for j in range(N):
            a.append(i%2)
            i//=2
        ret.append(a)
    return ret

    print(" ".join([str(i) for i in s]))

    print("\n".join([str(i) for i in s]))

    ret= []
    for i in range(2, int(n ** 0.5) + 1):
        while n % i == 0:
            n//=i
            ret.append(i)
            break
        ret.append(n)
    return ret

        return 0
        return 1
        return 0
        return n
    ret=1
    for i in range(n - r + 1, n + 1):
        ret*=i
        ret=ret%mod
    bunbo=1
    for i in range(1, r + 1):
        bunbo*=i
        bunbo=bunbo%mod
    ret= (ret*inv(bunbo,mod))%mod
        pass
    return ret

    return power(n,mod-2)

        return 1
        return (power(n,p//2,mod_)**2)%mod_
        return (n*power(n,p-1,mod_))%mod_

    l=left
    r=right
        x= (l+r)//2
        x= (l+r)/2
    while r-l > seido:
            x= (l+r)//2
            x= (l+r)/2
                r=x
                l=x
            r=x
            l=x
        return r
        return l
        return l
        return r

        list_=list(list_)
    l=0
    r=len(list_)
    x= (l+r)//2
    while r-l > 1:
        x= (l+r)//2
            return x
            r=x
            l=x
        return l
        return r
        self.parent=list(range(maxnum))
        self._size= [1]*maxnum
        self.rank= [0]*maxnum
        return self._size[self.root(a)]
        rank=0
        cur=a
        while True:
                return cur
                self.parent[cur]=self.parent[self.parent[cur]]
                cur=self.parent[cur]
                rank+=1
        ra=self.root(a)
        rb=self.root(b)
            return self
        self._size[ra]+=self._size[rb]
        self.parent[rb]=ra
        return self
    main()
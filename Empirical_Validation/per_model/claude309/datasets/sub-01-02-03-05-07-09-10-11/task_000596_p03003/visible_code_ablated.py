sys.setrecursionlimit(1000000)
     input()
     input()
    if k == 0:
         
    if k == 1:
         
    ret=1
        ret*=i
        ret%=mod
        ret*=pow(i,mod-2,mod)
        ret%=mod
     
        self.size=1
            self.size=self.size<<1
            n=n//2
        self.arr= [self.unit()for i in range(self.size*2)]
         
         
        k+=self.size-1
        self.arr[k]=val
            k= (k-1)//2
            self.arr[k]=self.op(self.arr[k*2+1],self.arr[k*2+2])
        L=l+self.size
        R=r+self.size
        s=self.unit()
        [MASK]
         
    st.update(k, (st.query(0,k+1))%MOD)
    n,m=getList()
    snums=getList()
    tnums=getList()
    index= {}
        if snum not in index:
            index[snum]= [n-i]
        else:
            index[snum].append(n-i)
    st=Segtree_op(len(snums))
    st.update(0,1)
        if tnum not in index:
            pass
        else:
                update_daikou(st,num)
    print(st.query(0, len(snums) + 1) % MOD)
if __name__ == "__main__":
    main()
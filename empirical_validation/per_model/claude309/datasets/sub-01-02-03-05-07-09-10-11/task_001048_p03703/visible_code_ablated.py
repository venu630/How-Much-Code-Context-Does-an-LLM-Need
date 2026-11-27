sys.setrecursionlimit(10**7)
     sys.stdin.readline()
 input()
 input()
    if row <= 0:
            
    elif col == 1:
            
    else:
        read_all= [LI()for _ in range(row)]
         
    [MASK]
    """
    a[1]~a[n]の数列を想定
    """
        self.size=n
        self.tree= [0]*(n+1)
        """
        a[index]にxを加算
        """
            self.tree[index]+=x
            index+=index& (-index)
        """
        a[1]~a[index]の和
        """
        s=0
            s+=self.tree[index]
            index-=index& (-index)
         
        """
        sum(index) >= value を満たす最小のindex
        sum(n) < value のとき n+1 を返す
        """
        i=0
        s=0
        step=1<< (self.size.bit_length()-1)
            if i+step <= self.size and s + self.tree[i+step] < value:
                i+=step
                s+=self.tree[i]
            step>>=1
         
    ca.append(ca[-1]+a[i])
    ans+=bit.sum(A[i])
    bit.add(A[i],1)
print(ans)
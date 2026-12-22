        self.N = n
        self.id_size=0
        self.root = self.node(1<<(n+self.id_size), 1<<(n+self.id_size),self.id_size)
        self.val_dic={}

                               

            re = []
                re += debug_node(nd.left)
            re.append(debug_info(nd))
                re += debug_node(nd.right)
             
        print("Debug - root =", self.root.value - 1, debug_node(self.root)[:50])

        self.id_size+=1
        self.root=self.node(1<<(self.N+self.id_size), 1<<(self.N+self.id_size),self.id_size)
        check=[]
        for val in self.val_dic:
            cnt=self.val_dic[val]
            self.val_dic[val]=0
            for j in range(cnt):
                self.append(val)
        self.append(v)

            self.val_dic[v]=0
        id=self.val_dic[v]
            self.rebuild(v)
            V=(v<<self.id_size)+id
            self.val_dic[v]+=1
            self._append(V)

        v += 1
        nd = self.root
        while True:
                 
                nd.cnt+=1
                nd.sum+=(v-1)>>self.id_size
                mi, ma = min(v, nd.value), max(v, nd.value)
                    nd.value = ma
                        nd = nd.left
                        v = mi
                        p = nd.pivot
                        nd.left = self.node(mi, p - (p&-p)//2,self.id_size)
                        
                    nd.value = mi
                        nd = nd.right
                        v = ma
                        p = nd.pivot
                        nd.right = self.node(ma, p + (p&-p)//2,self.id_size)
                        

        cnt=k
        nd=self.root
        [MASK]

             
        cnt=k
        res_sum=0
        nd=self.root
        while True:
                    k-=nd.left.cnt+1
                    res_sum+=nd.left.sum+((nd.value-1)>>self.id_size)
                        nd=nd.right
                             
                    res_sum+=nd.left.sum+((nd.value-1)>>self.id_size)
                     
                    nd=nd.left
                     
                    k-=1
                    res_sum+=((nd.value-1)>>self.id_size)
                    nd=nd.right
                    print(cnt,self.size,nd.value-1,nd.right)
                    self.debug()
                         

        res_sum=self.sum
            res_sum-=self.kth_sum(self.size-k-2)
             
                 

        while nd.left:
            nd=nd.left
         

        while nd.right:
            nd=nd.right
         

        v += 1
        nd = self.root
        prev = 0
        prev = nd.value
        while True:
                    nd = nd.left
                       
                prev = nd.value
                    nd = nd.right
                       

        v += 1
        nd = self.root
        prev = 0
        prev = nd.value
        while True:
                prev = nd.value
                    nd = nd.left
                       
                    nd = nd.right
                       

    @property
             
         

    @property
             
         

    @property
         

    @property
         

        id=self.val_dic[v]-1
                
        V=(v<<self.id_size)+id
        self._delete(V)
        self.val_dic[v]-=1

        v += 1
        nd = self.root
        prev = nd
        while v != nd.value:
            prev = nd
            nd.cnt-=1
            nd.sum-=(v-1)>>self.id_size
                    nd = nd.left
                    
                    nd = nd.right
                    
        nd.cnt-=1
        nd.sum-=(v-1)>>self.id_size
                prev.right=None
                prev.left=None
                    prev.left=None
                    prev.right=None
            nd.value = self.leftmost(nd.right).value
            self._delete(nd.value - 1, nd.right, nd)
            nd.value = self.rightmost(nd.left).value
            self._delete(nd.value - 1, nd.left, nd)


             

         

            self.value = v
            self.pivot = p
            self.left = None
            self.right = None
            self.cnt=1
            self.sum=(v-1)>>m

import sys



for _ in range(int(input())):
    q=list(map(int,input().split()))
        a,b=q[1:]
        A.append(a+10**9)
        B+=b
        S+=a
        n=A.size
        mid=A.kth((n+1)//2-1)-10**9
        smallsum=A.kth_sum((n+1)//2-1)
        smallsum-=((n+1)//2)*10**9
        print(mid,S-2*smallsum+B+(n%2)*mid)
        self.start= [0]* (n+1)
        self.elist= [0]*len(edges)
            self.start[e[0]+1]+=1
            self.start[i]+=self.start[i-1]
        counter=self.start[::]
            self.elist[counter[e[0]]]=e[1]
            counter[e[0]]+=1
        self.__n=n
        self.__edges= []
         
        assert 0<=s<self.__n and 0<=t<self.__n
        self.__edges.append([s,t])
        g=CSR(self.__n,self.__edges)
        now_ord=group_num=0
        visited= []
        low= [0]*self.__n
        order= [-1]*self.__n
        ids= [0]*self.__n
        parent= [-1]*self.__n
            if order[root] == -1:
                stack= [root,root]
                    v=stack.pop()
                    if order[v] == -1:
                        visited.append(v)
                        low[v]=order[v]=now_ord
                        now_ord+=1
                            t=g.elist[i]
                            if order[t] == -1:
                                stack+= [t,t]
                                parent[t]=v
                            else:
                                low[v]=min(low[v],order[t])
                    else:
                        if low[v] == order[v]:
                                u=visited.pop()
                                order[u]=self.__n
                                ids[u]=group_num
                                if u == v:
                                    
                            group_num+=1
                        if parent[v] != -1:
                            low[parent[v]]=min(low[parent[v]],low[v])
            ids[i]=group_num-1-x
         
        """
        強連結成分のリストを返す。この時、リストはトポロジカルソートされている
        [[強連結成分のリスト], [強連結成分のリスト], ...]
        """
        group_num,ids=self.scc_ids()
        counts= [0]*group_num
            counts[x]+=1
        groups= [[]for _ in range(group_num)]
            groups[x].append(i)
         
        self.n=n
        self.res= [0]*self.n
        self.scc=SccGraph(2*n)
        self.scc.add_edge(2*i+ (not f),2*j+g)
        self.scc.add_edge(2*j+ (not g),2*i+f)
        """
        条件を足す割当が存在するかどうかを判定する。割当が存在するならばtrue、そうでないならfalseを返す。
        """
        group_num,ids=self.scc.scc_ids()
            if ids[2*i] == ids[2*i + 1]:  
            self.res[i]= (ids[2*i]<ids[2*i+1])
         
        """
        最後に呼んだ satisfiable の、クローズを満たす割当を返す。
        """
         
input()
    X,Y=map(int,input().split())
    XY.append((X,Y))
[MASK]
if ts.satisfiable():
    print('Yes')
    print('\n'.join(map(str, (xy[r] for r, xy in zip(ts.result(), XY)))))
else:
    print('No')
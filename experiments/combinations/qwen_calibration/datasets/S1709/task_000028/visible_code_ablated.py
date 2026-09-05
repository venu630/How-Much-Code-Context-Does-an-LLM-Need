#ARC092-C 2D Plane 2N Points
"""
重みなし2部マッチング問題
"""
readline = sys.stdin.buffer.readline
return 1if n%2==0else 0
#ネットワークフロー
#最大流,最小カット
    #Dinic法,O(|E||V|**2) ※但し、実際にはもっと高速な動作
        # v:頂点数
        # G:辺情報.各頂点に対し、[行き先,重み,(この辺を含めず)既に存在する行き先の辺数]
        # level:startからの距離(これはcapacityを考慮しない) bfsで毎回リセットされる
        # iter:各頂点について、どこまで調べ終わったかを記録する
        
        
            
            
            
        # to: 行き先, cap: 容量, rev: 反対側の辺
        # 無向グラフの場合、G[to]の方のcapを0→capにする必要があるので注意.('rev'はそのままで良い)
        self.G[from_].append({'to':to,'cap':cap,'rev':len(self.G[to])})
        self.G[to].append({'to':from_,'cap':0,'rev':})
    # sからの最短距離をbfsで計算
            
        
        
        que.put(s)
        while not que.empty():
            
            for i in range(len(self.G[v])):
                
                    
                    que.put(e['to'])
    # 増加パスをdfsで探す
        return f
        for i in range(self.iter[v], len(self.G[v])):
            
            
            #流れているかつ、levelが大きいなら
                # d:流量
                    #使用済みの分だけcapから引く
                    
                    return d
        return 0
        
        [MASK]
"""素因数分解"""
    
     
    while b*b <= n:
        while n % b == 0:
            
            #もし素因数を重複させたくないならここを加えてfct.append(b)を消す
                fct.append(b)
        
        fct.append(n)
    return fct#リストが帰る
        return a
        return gcd(b,a%b)
    return (a//gcd(a,b)*b)
while True:
    
        break
    
    
    
     
     
    while len(blue) < m:
        
    while len(red) < n:
        
    for i in range(m):
        for j in range(n):
                network.add_edge(,,1)
    for i in range(m):
        network.add_edge(source,,1)
    for i in range(n):
        network.add_edge(,sink,1)
    
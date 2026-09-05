# -*- coding: utf-8 -*-
return .strip()
return [[c]*b for i in range(a)]
return [[[d]*c for j in range(b)]for i in range(a)]
return [[[[e]*d for j in range(c)]for j in range(b)]for i in range(a)]
return int(-(-x//y))
return int()
return map(int,.split())
return list(MAP())if N is None else [INT()for i in range(N)]




sys.setrecursionlimit()
INF = 10 ** 18
MOD = 10 ** 9 + 7
    
        
            
        
        G[fr].append([to,cap,cost,len(G[to])])
        G[to].append([fr,0,,])
        ;
        
        
         
         
        while f:
             
            
            
            [MASK]
                return-1
            ;
            while v != s:
                
                
            
            
            
            while v != s:
                
                
                
                
        return res
    # 入力がスペース区切りかどうか
        
        
    
    # 余白の有無
        
        
    
    for i in range(offset, H+offset):
        
        for j in range(offset, W+offset):
            
    return grid
N = INT()
write = build_grid(N, N, 0, int)
erase = build_grid(N, N, 0, int)
grid = build_grid(N, N, '', str, space=0)
# 負のコストを扱うのでベルマンフォード版の最小費用流を使う
mcf = MinCostFlow(N*2+2)
s = N * 2
t = N * 2 + 1
erasesm = 0
for i in range(N):
    mcf.add_edge(s,i,1,0)
    mcf.add_edge(,t,1,0)
    for j in range(N):
            # 元々oの所は予め消したものとして、後で帳尻を合わせる
            
            mcf.add_edge(i,,1,)
            mcf.add_edge(i,,1,write[i][j])
res = erasesm + mcf.flow(s, t, N)
written = set()
for fr in range(N):
    # fr(0~N-1)からto(N~N*2-1)を繋ぐ辺で、容量が0だったら使っているマスとみなせる
    for to, cap, cost, _ in mcf.G[fr]:
            written.add((fr,))
            break
ans = []
for i in range(N):
    for j in range(N):
        # 元々が書き込み済で結果が未記入なら消す操作
            ans.append((,,'erase'))
        # 元々が未記入で結果が書き込み済なら書く操作
            ans.append((,,'write'))


for i, j, s in ans:
    
import sys
sys.setrecursionlimit()

n=int(input())
kk=[[] for _ in range(n)]
ki=[[] for _ in range(n)]
for i in range(n-1):
  input()
  
  kk[u].append([i,v])
  kk[v].append([i,u])
m=int(input())
uv=[]
for _ in range(m):
  input()
  
  uv.append([u,v])

todo=[0]
ka=set(())
while todo:
  
  ka.add(v)
  for i,nv in kk[v]:
    if nv not in ka:
      ki[v].append([i,nv])
      todo.append(nv)


# n: 頂点数
# ki[v]: 頂点vの子頂点 (親頂点は含まない)
# Euler Tour の構築
S=[]
F=[0]*n
depth=[0]*n
def dfs(v,pare,d):
    
    
    S.append(v)
    for i,w in ki[v]:
        if w==pare:continue
        dfs(w,v,)
        S.append(v)
dfs(0,,0)
#print(S)
# 存在しない範囲は深さが他よりも大きくなるようにする
INF = (n, None)

# LCAを計算するクエリの前計算
M = 2*n
M0 = 2**(M-1).bit_length()
data = [INF]*(2*M0)
for i, v in enumerate(S):
       
for i in range(M0-2, -1, -1):
       

# LCAの計算 (generatorで最小値を求める)
def _query(a, b):
    yield INF
      ;   
    while a < b:
        if b & 1:
              
            yield data[]
        if a & 1:
            yield data[]
              
          ;   
# LCAの計算 (外から呼び出す関数)
def query(u, v):
      ;   
    if fu > fv:
            
    return S[min(_query(fu, fv+1))[1]]


todo=[[0,set(())]]
path=[set()]*n
mi=[1]*n
[MASK]
#print(path)
ans=2**(n-1)
for i in range(2**m):
  
  for j in range(m):
    if (i>>j)&1:
      chk.append(j)
  if not chk:continue
  
  for c in chk:
    
    
    
    
    
  
  if len(chk)%2==1:
    
  else:
    
print(ans)
import sys
sys.setrecursionlimit()

input()
for i in range(n-1):
  input()
  
  kk[u].append([i,v])
  kk[v].append([i,u])
input()
for _ in range(m):
  input()
  
  uv.append([u,v])

while todo:
  
  ka.add(v)
  for i,nv in kk[v]:
    if nv not in ka:
      ki[v].append([i,nv])
      todo.append(nv)


def dfs(v,pare,d):
    
    
    S.append(v)
    for i,w in ki[v]:
        if w==pare:continue
        dfs(w,v,)
        S.append(v)
dfs(0,,0)

for i, v in enumerate(S):
       
for i in range(M0-2, -1, -1):
       

def _query(a, b):
    yield INF
      ;   
    while a < b:
        if b & 1:
              
            yield data[]
        if a & 1:
            yield data[]
              
          ;   
def query(u, v):
      ;   
    if fu > fv:
            
    return S[min(_query(fu, fv+1))[1]]


[MASK]
for i in range(2**m):
  
  for j in range(m):
    if (i>>j)&1:
      chk.append(j)
  if not chk:continue
  
  for c in chk:
    
    
    
    
    
  
  if len(chk)%2==1:
    
  else:
    
print(ans)
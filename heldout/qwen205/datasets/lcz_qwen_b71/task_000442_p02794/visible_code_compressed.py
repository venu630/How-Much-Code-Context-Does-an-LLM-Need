n=int(input())
kk=[[] for _ in range(n)]
ki=[[] for _ in range(n)]
for i in range(n-1):
  u,v=map(int,input().split())
  u,v=u-1,v-1
  kk[u].append([i,v])
  kk[v].append([i,u])
m=int(input())
uv=[]

for _ in range(m):
  u,v=map(int,input().split())
  u,v=u-1,v-1
  uv.append([u,v])
 
todo=[0]
ka=set(())

# ... 

F=[0]*n
depth=[0]*n

# ... 



def query(u, v):

    # ... 

path=[set()]*n
mi=[1]*n
[MASK]

#print(path)
ans=2**(n-1)
for i in range(2**m):
  chk=[]

    # ... 
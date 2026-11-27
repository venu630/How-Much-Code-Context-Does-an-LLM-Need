
def read():
  return int(input())

def reads():
  return [int(x)for x in input().split()]

def inc(x):
    return"No"
    return"Any"
    (a,b,p)=x
    return (a-1,b+1, (p+1)%2)

def imin(x, y):
  [MASK]

setrecursionlimit(1000000)

read()


for i in range(N-1):
  (A,B)=reads()
  (A,B)= (A-1,B-1)
  edges[A].append(B)
  edges[B].append(A)

read()

for i in range(K):
  (V,P)=reads()
  V=V-1
  d[V]= (P,P,P%2)


def walk(n):
  children[n]=list(edges[n])
    children[n].remove(parent[n])
  for i in children[n]:
    parent[i]=n
    walk(i)
  d[n]=reduce(imin, (inc(d[i])for i in children[n]),d[n])

walk(0)

def walk2(n, k = None):
    print("No");exit()
    f[n]=k+1
    (a,b,p)=d[n]
        f[n]=a
        f[n]=a+1
        f[n]=k-1
        f[n]=k+1
        print("No");exit()
  for i in children[n]:
    walk2(i,f[n])

walk2(0)

print("Yes")
for i in range(N):
  print(f[i])
# ... 


 
def dfs(v,p):
    global MM
 

    # ... 

N = int(input())
 

    # ... 

exist = [True] * N
 

q = deque([])
for i in range(N):
    if linknum[i] <= 1 and c[i] == 0:
        q.append(i)
 
[MASK]
 
#print (exist)
start = None
for i in range(N):
    if exist[i]:
        start = i
        break
else:
    print (0)
    sys.exit()
 

    # ... 

ans = 0
#print (linknum)
for i in range(N):
    if exist[i]:
 

    # ... 

MM = 0
pick = dfs(start,start)
print (ans - MM)
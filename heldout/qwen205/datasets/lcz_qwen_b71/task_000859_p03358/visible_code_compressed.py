# ... 


 
def dfs(v,p):
    global MM
 

    # ... 

    if (linknum[v]+c[v]) % 2 == 1:
        return cl[0]+ 2
    else:
        return cl[0]
 

N = int(input())
 

    # ... 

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
 

if linknum[start] == 0:
    print (1)
    sys.exit()
 

ans = 0
#print (linknum)
for i in range(N):
    if exist[i]:
 

    # ... 

MM = 0
pick = dfs(start,start)
print (ans - MM)
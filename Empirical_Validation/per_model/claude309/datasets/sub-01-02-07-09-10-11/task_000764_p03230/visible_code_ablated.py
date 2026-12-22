sys.setrecursionlimit(10**6)
def mycol(data,col):
         
def mysort(data,col,reverse_flag):
    data.sort(key=lambda x:x[col],reverse=reverse_flag)
     
def mymax(data):
    M=-1*float("inf")
    for i in range(len(data)):
        m=max(data[i])
        M=max(M,m)
     
def mymin(data):
    m=float("inf")
    for i in range(len(data)):
        M=min(data[i])
        m=min(m,M)
     
def mycount(ls,x):
    l=bisect_left(ls,x)
    r=bisect_right(ls,x)
     
def myoutput(ls,space=True):
    [MASK]
def I():
     input()
def MI():
     input()
def RI():
     input()
def CI(n):
      input()   
def LI(n):
      input()   
def S():
     input()
def MS():
     input()
def RS():
     input()
def CS(n):
      input()   
def LS(n):
      input()   
if a*b==n*2:
    print("Yes")
    print(b)
    d= [ [0]*a for _ in range(b)]
    for i in range(1,a+1):
        d[i-1][i-1]=i
        d[i][i-1]=i
    c=b
    for i in range(b):
        for j in range(a):
            if d[i][j]==0:
                d[i][j]=c
                d[j+1][i]=c
                c+=1
    for i in range(b):
        print(a,end=" ")
        myoutput(d[i],space=True)
else:
    print("No")
sys.setrecursionlimit(10**6)
def mycol(data,col):
         
def mysort(data,col,reverse=False):
    data.sort(key=lambda x:x[col],reverse=revese)
     
def mymax(data):
    M=-1*float('inf')
    for i in range(len(data)):
        m=max(data[i])
        M=max(M,m)
     
def mymin(data):
    m=float('inf')
    for i in range(len(data)):
        M=min(data[i])
        m=min(m,M)
     
def mycount(ls,x):
    l=bisect_left(ls,x)
    r=bisect_right(ls,x)
     
def mydictvaluesort(dictionary):
       
def mydictkeysort(dictionary):
       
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
for i in range(n):
    if i%2==1:
        ls.append(a[i])
    else:
        ls.insert(0,a[i])
if n%2==1:
    myoutput(ls)
else:
    ls.reverse()
    myoutput(ls)
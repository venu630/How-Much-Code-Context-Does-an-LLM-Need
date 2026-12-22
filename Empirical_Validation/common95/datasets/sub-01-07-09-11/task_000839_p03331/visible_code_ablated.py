sys.setrecursionlimit(10**6)

INF = float('inf')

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
    if space:
        if len(ls)==0:
            print(' ')
        elif type(ls[0])==str:
            print(' '.join(ls))
        elif type(ls[0])==int:
            print(' '.join(map(str,ls)))
        else:
            print('Output Error')
    else:
        if len(ls)==0:
            print('')
        elif type(ls[0])==str:
            print(''.join(ls))
        elif type(ls[0])==int:
            print(''.join(map(str,ls)))
        else:
            print('Output Error')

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


mod = 10**9 + 7

n = I()

m = INF
[MASK]
print(m)
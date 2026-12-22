sys.setrecursionlimit(10**7)
def LI():     sys.stdin.readline()
def LI_():     sys.stdin.readline()
def LF():     sys.stdin.readline()
def LS():  sys.stdin.readline()
def I():  sys.stdin.readline()
def F():  sys.stdin.readline()
def S():  input()
def pf(s):  print(s, flush=True)
def bs(f, mi, ma):
    mm=-1
    while ma > mi:
        mm= (ma+mi)//2
        if f(mm):
            mi=mm+1
        else:
            ma=mm
    if f(mm):
         
     
def main():
    rr= []
    def f(hi,hm):
        n,m=LI()
        a= [S()for _ in range(n)]
        t=I()
        d= {}
        for _ in range(t):
            c,i=LS()
            d[c]=int(i)
        t=I()
        mv= [LS()for _ in range(t)]
        t=I()
        p= [I()for _ in range(t)]
        b= [[d[c]for c in s]for s in a]
        cu= [0,0]
        dms= []
        for c,i in mv:
            i=int(i)
            for _ in range(i):
                if c == 'D':
                    cu[0]+=1
                elif c == 'U':
                    cu[0]-=1
                elif c == 'R':
                    cu[1]+=1
                else:
                    cu[1]-=1
                dm=b[cu[0]][cu[1]]
                if dm > 0:
                    dms.append(dm)
        dl=len(dms)
        fm= {}
        sh=hi
        si=dl
        for i in range(dl):
            if dms[i] >= sh:
                si=i
                
            sh-=dms[i]
        pl=len(p)
        def ff(k):
            if k == 0:
                 
            if k in fm:
                 
            r= (0,sh)
            for i in range(pl):
                [MASK]
            fm[k]=r
             
        r=ff(2**pl-1)
        if r[0] == dl:
            
        
    while True:
        n,m=LI()
        if n == 0:
            
        rr.append(f(n,m))
    
print(main())
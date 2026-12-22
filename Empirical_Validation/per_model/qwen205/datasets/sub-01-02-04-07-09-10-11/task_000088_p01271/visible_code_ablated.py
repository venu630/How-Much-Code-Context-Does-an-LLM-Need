sys.setrecursionlimit(10**7)
def LI():     sys.stdin.readline()
def LI_():     sys.stdin.readline()
def LF():     sys.stdin.readline()
def LS():  sys.stdin.readline()
def I():  sys.stdin.readline()
def F():  sys.stdin.readline()
def S():  input()
def pf(s):  print(s, flush=True)
def main():
    rr= []
    while True:
        w,h=LI()
            
        print(w,h)
        la= ["#"* (w+2)]
        ra= ["#"* (w+2)]
        for _ in range(h):
            l,r=LS()
            la.append("#{}#".format(l))
            ra.append("#{}#".format(r))
        la.append("#"* (w+2))
        ra.append("#"* (w+2))
        ls=None
        rs=None
        lp=None
        rp=None
        [MASK]
        lla= []
        rra= []
        for i in range(h+2):
            tl= []
            tr= []
            for j in range(w+2):
                    tl.append(None)
                    tl.append(1)
                    tr.append(None)
                    tr.append(1)
            lla.append(tl)
            rra.append(tr)
        def search(s):
            q= []
            q.append(s)
            v=set()
            v.add(s)
            qi=0
            while len(q) > qi:
                u=q[qi]
                qi+=1
                for di, dj in dd:
                    li=u[0][0]
                    lj=u[0][1]
                        li+=di
                        lj+=dj
                    ri=u[1][0]
                    rj=u[1][1]
                        ri+=di
                        rj-=dj
                    uv= ((li,lj), (ri,rj))
                        
                    v.add(uv)
                         
                        
                        
                    q.append(uv)
             
            rr.append('Yes')
            rr.append('No')
    
print(main())
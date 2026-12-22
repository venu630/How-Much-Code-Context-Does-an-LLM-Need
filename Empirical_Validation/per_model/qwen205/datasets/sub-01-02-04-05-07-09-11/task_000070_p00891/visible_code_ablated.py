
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

    def f(w,h,p):
        a= [S()for _ in range(h)]
        b= [S()for _ in range(p)]
        im= []
            t= []
                k=0
                [MASK]
                    t.append((k>>i)&1)
                t[-6:]=t[len(t)-6+len(t)-w:]
            im.append(t)

        ip= []
            t= []
                u=0
                    u=u*2+im[i][k]
                t.append(u)
            ip.append(t)

        pt= []
            t= []
                k=0
                    k=ord(c)-ord('A')
                    k=ord(c)-ord('a')+26
                    k=ord(c)-ord('0')+52
                    k=62
                    k=63
                    t.append((k>>i)&1)
            pt.append(t[:p])
        pt2= [[pt[j][i]for j in range(p)]for i in range(p)]

        pts=set()
        pp= [(0,p,1),(p-1,-1,-1)]
            i1,i2,i3=pp[k%2]
            j1,j2,j3=pp[k//2%2]
            u= []
            u2= []
                t=0
                t2=0
                    t=t*2+pt[i][j]
                    t2=t2*2+pt2[i][j]
                u.append(t)
                u2.append(t2)
            pts.add(tuple(u))
            pts.add(tuple(u2))

        r=0
                f=0
                    ff=1
                            ff=0
                            
                        f=1
                        
                    r+=1
                    


         

        n,m,l=LI()
            
        rr.append(f(n,m,l))

    


print(main())
def LI():     sys.stdin.readline()
def I():  sys.stdin.readline()
def LS():    sys.stdin.readline()
def S():  sys.stdin.readline()
def IR(n):
        
def LIR(n):
        
def SR(n):
        
def LSR(n):
        

sys.setrecursionlimit(1000000)
mod = 1000000007

def A():
    h,w=LI()
    s=SR(h)
    ans=1
    for y in range(h):
        for x in range(w):
                for y_ in range(h):
                    for x_ in range(w):
                            ans=max(ans,abs(y-y_)+abs(x-x_))
    print(ans)
    

def B():

    def quickhull(l,r,s,k,il,ir):
            
        su= []
        sd= []
        a= (r[0]-l[0],r[1]-l[1])
        for x,y in s:
            b= (x-l[0],y-l[1])
            cro=cross(a,b)
                su.append((x,y))
                sd.append((x,y))

        ind= (ir-il)/2

            c,d=direction(l,r,su[0])
            p=su[0]
            for i in range(1,len(su)):
                c_,d_=direction(l,r,su[i])
                    c,d=c_,d_
                    p=su[i]
            i=ir+ind
            k.append((tuple(p),i))
            b= (l[0]-p[0],l[1]-p[1])
            c= (p[0]-r[0],p[1]-r[1])
            s1= []
            s2= []
            for x,y in su:
                b_= (x-p[0],y-p[1])
                c_= (x-r[0],y-r[1])
                cro_b,cro_c=cross(b,b_),cross(c,c_)
                
                    
                        s1.append((x,y))
                        s2.append((x,y))
            quickhull(l,p,s1,k,il,i)
            quickhull(r,p,s2,k,ir,i)

            c,d=direction(l,r,sd[0])
            p=sd[0]
            for i in range(1,len(sd)):
                c_,d_=direction(l,r,sd[i])
                    c,d=c_,d_
                    p=sd[i]
            i=il+ind
            k.append((tuple(p),i))
            b= (l[0]-p[0],l[1]-p[1])
            c= (p[0]-r[0],p[1]-r[1])
            s1= []
            s2= []
            for x,y in sd:
                b_= (x-p[0],y-p[1])
                c_= (x-r[0],y-r[1])
                cro_b,cro_c=cross(b,b_),cross(c,c_)
                
                    
                        s1.append((x,y))
                        s2.append((x,y))
            quickhull(l,p,s1,k,il,i)
            quickhull(p,r,s2,k,i,ir)
        k.sort(key=lambda x:x[1])
         

    def cross(a,b): 
         

    def direction(l,r,p): 
        a=r[1]-l[1]
        b=l[0]-r[0]
         

    def manh(x,y):
         
    h,w=LI()
    c=SR(h)
    s= []
    for y in range(h):
        for x in range(w):
                s.append([x,y])
    n=len(s)
    [MASK]
    

def C():
    n=I()

    

def D():
    n=I()

    

def E():
    n=I()

    

def F():
    n=I()

    

def G():
    n=I()

    

def H():
    n=I()

    

def I_():
    n=I()

    

def J():
    n=I()

    

    B()
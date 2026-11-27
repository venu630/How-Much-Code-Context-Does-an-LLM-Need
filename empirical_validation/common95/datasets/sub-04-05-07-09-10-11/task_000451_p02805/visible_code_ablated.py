import sys
INF = float("inf")
import sys
import cmath
import math
INF = float("inf")
EPS = 1e-9
def ctc(p1, r1, p2, r2):
        p1,p2=p2,p1
        r1,r2=r2,r1
    d=abs(p1-p2)
    
         
    [MASK]
def inner(p1, c1, p2, c2):
    coeff1=c1/(c1+c2)
    coeff2=c2/(c1+c2)
     
def intersection(p1, r1, p2, r2):
    status=ctc(p1,r1,p2,r2)
    d=abs(p1-p2)
         
    
         
    
         
    
            p1,p2=p2,p1
            r1,r2=r2,r1
        d=abs(p1-p2)
        cos= (r1**2+d**2-r2**2)/(2*r1*d)
        angle=math.acos(cos)
        phi=cmath.phase(p2-p1)
         
            
            
        
def circle_in(p, o, r1, allow_on_edge=True):
         
         
def solve(N: int, x: "List[int]", y: "List[int]"):
    circles= [xx+1j*yy for xx,yy in zip(x,y)]
    left=-1
    right=1500
        mid= (left+right)/2.0
        flag=False
        intsecs= []
                a=intersection(circles[i],mid,circles[j],mid)
                    flag=True
                    
                intsecs+=a
                
            left=mid
            
        
            all_in_one=True
                    all_in_one=False
                    
                flag=True
                
            right=mid
            left=mid
    print(right)
    
def main():
    def iterate_tokens():
                yield word
    tokens=iterate_tokens()
    N=int(next(tokens))
    x= [int()]* (N)
    y= [int()]* (N)
        x[i]=int(next(tokens))
        y[i]=int(next(tokens))
    solve(N,x,y)
    main()
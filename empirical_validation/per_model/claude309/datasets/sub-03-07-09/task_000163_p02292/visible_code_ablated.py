import math
EPS=1e-10


        self.x=x
        self.y=y
    
              ;
              
           
    
              
    
              
   
         
          
    
        if self.y-other.y==0:
             
        else:
             
            
            


        self.p1=p1
        self.p2=p2
          
          


        self.c=c
        self.r=r

             
             
   
    
        self.ps=ps
        self.size=len(ps)
  
    
           
        self.ps[i]=p               
           
    
        self.ps.insert(i,p)
        self.size+=1
        self.size-=1
         
        self.ps.sort()
         
         
        
         
          
    
      
       turtle.screensize(800,800,"black")
       turtle.title("Polygon convex hull")
       turtle.setworldcoordinates(-400,-400,400,400) 

       t=turtle.Turtle() 
       
       t.pencolor("red")
       for pt in self.ps:
           t.goto(pt.x,pt.y)
           t.dot(10,'white')
       
 


           


           


           



           

    base = s.p2 - s.p1
    r = dot(p - s.p1, base) / norm(base)
          


       

                

    
    if (dot(s.p2 - s.p1, p - s.p1) < 0.0):
           
    if (dot(s.p1 - s.p2, p - s.p2) < 0.0):
           
      



          


          




COUNTER_CLOCKWISE = 1;
CLOCKWISE = -1;
ONLINE_BACK = -2;
ONLINE_FRONT = 2;
ON_SEGMENT = 0;

    a = p1 - p0
    b = p2 - p0
    if (cross(a, b) > EPS):
         
    if (cross(a, b) < -EPS):
         
    if (dot(a, b) < -EPS):
         
    if (norm(a) < norm(b)):
         
    
     ;


    a = p1 - p0
    b = p2 - p0  
    tmp=cross(a,b)
    if tmp > EPS:
         
    elif abs(tmp)<EPS and norm(a)<=norm(b):
           
    elif abs(tmp)<EPS and norm(a)>norm(b):
           
    else:
         


            

               
                    


        


    if (intersectSG(s1, s2)):
         
        
           




s= [int(x) for x in input().split()]
p0=Point(s[0],s[1])
p1=Point(s[2],s[3])

q=int(input())
[MASK]
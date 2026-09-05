        
        
         ;
         
    
         
    
         
        
        
        if self.y-other.y==0:
             
        else:
             
           
        
        
        
        
        
        
           
           
        
        
    
         
        
         
        self.ps.insert(i,p)
        
        
         
        self.ps.sort()
       
       
         
          
       turtle.screensize(800,800,"black")
       turtle.title("Polygon convex hull")
       turtle.setworldcoordinates(,,400,400)
       
       t.pencolor("red")
       for pt in self.ps:
           t.goto(pt.x,pt.y)
           t.dot(10,'white')
     
     
     
     
    
    
     
     
      
    if (dot(s.p2 - s.p1, p - s.p1) < 0.0):
         
    if (dot(s.p1 - s.p2, p - s.p2) < 0.0):
         
     
     
     
    
    
    if (cross(a, b) > EPS):
         
    if (cross(a, b) < -EPS):
         
    if (dot(a, b) < -EPS):
         
    if (norm(a) < norm(b)):
         
     ;
    
    
    
    if tmp > EPS:
         
    elif abs(tmp)<EPS and norm(a)<=norm(b):
         
    elif abs(tmp)<EPS and norm(a)>norm(b):
        
    else:
        
      
     
    if (intersectSG(s1, s2)):
         
     
        
     
            
    ;
    ;
    ;
     ;
      ;
input()
[MASK]
import math
EPS=1e-10


        self.x=x
        self.y=y
    
              ;
              
           
    
              
    
              
   
         
          
    
             
             
            
            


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
          


       

                

    
           
           
      



          


          




COUNTER_CLOCKWISE = 1;
CLOCKWISE = -1;
ONLINE_BACK = -2;
ONLINE_FRONT = 2;
ON_SEGMENT = 0;

    a = p1 - p0
    b = p2 - p0
         
         
         
         
    
     ;


    a = p1 - p0
    b = p2 - p0  
    tmp=cross(a,b)
         
           
           
         


            



        


         
        
           

               
                    


    base = s2.p2 - s2.p1;
    d1 = abs(cross(base, s1.p1 - s2.p1));
    d2 = abs(cross(base, s1.p2 - s2.p1));
    t = d1 / (d1 + d2);
           ;
                                                                                                                                                       


q=int(input())
[MASK]
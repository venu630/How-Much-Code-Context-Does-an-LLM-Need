
class Point():

    def __init__(self,x,y):
        
        
    
    def __sub__(self,p):
         ;
    def __add__(self,p):
         
           
    def __mul__(self,a): 
         
    def __truediv__(self,a): 
         
   
    def __str__(self):
        
    def __repr__(self):
        
    
    def __lt__(self, other):    
        if self.y-other.y==0:
             
        else:
             
            
    def __eq__(self, other):    
           


class Segment():
    def __init__(self,p1, p2):
        
        
    def __str__(self):
        
    def __repr__(self):
        


class Circle():
    def __init__(self,c, r):
        
        

    def __str__(self):
           
    def __repr__(self):
           
   
    
class Polygon():
    def __init__(self,ps=[]):
        
        
  
    def __getitem__(self, i):
         
    def __setitem__(self,i,p): 
        
    def __iter__(self):     
         
    
    def addpoint(self,i,p):
        self.ps.insert(i,p)
        
    def delpoint(self,i):
        
         
    def sortYX(self):
        self.ps.sort()
    def __str__(self):
       
    def __repr__(self):
       
        
    def __len__(self):
         
    def __eq__(self, other):  
          
    
    def draw(self):
      
       turtle.screensize(800,800,"black")
       turtle.title("Polygon convex hull")
       turtle.setworldcoordinates(,,400,400)

       
       
       t.pencolor("red")
       for pt in self.ps:
           t.goto(pt.x,pt.y)
           t.dot(10,'white')
       
 


def norm(p):  
     


def length(p):
     


def dot(a, b) :
     



def cross( a, b) :
     

def project(s, p):
    
    
     


def getDistance(a, b) :
     

def getDistanceLP(l, p) :
      

    
def getDistanceSP(s, p) :
    if (dot(s.p2 - s.p1, p - s.p1) < 0.0):
         
    if (dot(s.p1 - s.p2, p - s.p2) < 0.0):
         
     



def isOrthogonalSG(s1, s2) :
     


def isParallelLN(s1,s2) :
     





def ccw(p0, p1, p2) :
    
    
    if (cross(a, b) > EPS):
         
    if (cross(a, b) < -EPS):
         
    if (dot(a, b) < -EPS):
         
    if (norm(a) < norm(b)):
         
    
     ;


def toleft(p0,p1,p2):
    
    
    
    if tmp > EPS:
         
    elif abs(tmp)<EPS and norm(a)<=norm(b):
         
    elif abs(tmp)<EPS and norm(a)>norm(b):
        
    else:
        


def reflect(s, p) :
      



def intersectSG(s1, s2) :
     


def getDistanceSG(s1, s2) :
    if (intersectSG(s1, s2)):
         
     
        

def intersectP4(p1, p2, p3, p4) :
     
            


def getCrossPoint(s1,s2) :
    ;
    ;
    ;
     ;
      ;
                                                                                                                                                       


input()
[MASK]
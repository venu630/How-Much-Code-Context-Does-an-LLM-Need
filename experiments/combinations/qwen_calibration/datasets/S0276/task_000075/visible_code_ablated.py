import math
EPS=1e-10


        self.x=x
        self.y=y
    
        return Point(self.x - p.x, self.y - p.y);
        return Point(self.x + p.x, self.y + p.y)
           
    
        return Point(self.x * a, self.y * a)
    
        return Point(self.x / a, self.y / a)
   
       return  str(self.x)+','+str(self.y)
        return  'Point('+str(self.x)+','+str(self.y)+')'
    
        if self.y-other.y==0:
            return self.x<other.x
        else:
            return self.y<other.y
            
        return abs(self.x-other.x)<EPS and  abs(self.y-other.y)<EPS


        self.p1=p1
        self.p2=p2
        return  'segment:('+str(self.p1)+';'+str(self.p2)+')'
        return  'segment:('+str(self.p1)+';'+str(self.p2)+')'


        self.c=c
        self.r=r

       return  'Circle:(center point: '+str(self.c)+'; radius: '+str(self.r)+')'
       return  'Circle:(center point: '+str(self.c)+'; radius: '+str(self.r)+')'
   
    
        self.ps=ps
        self.size=len(ps)
  
    
        return self.ps[i]  
        self.ps[i]=p               
        return self.ps  
    
        self.ps.insert(i,p)
        self.size+=1
        self.size-=1
        return self.ps.pop(i)
        self.ps.sort()
       return  'Polygon:'+str(tuple(self.ps))
       return  'Polygon:'+str(tuple(self.ps))
        
        return len(self.ps)
         return self.ps==other.ps
    
      
       turtle.screensize(800,800,"black")
       turtle.title("Polygon convex hull")
       turtle.setworldcoordinates(-400,-400,400,400) 

       t=turtle.Turtle() 
       
       t.pencolor("red")
           t.goto(pt.x,pt.y)
           t.dot(10,'white')
       
 


    return p.x * p.x + p.y * p.y


    return math.sqrt(p.x * p.x + p.y * p.y)


    return a.x * b.x + a.y * b.y



    return a.x * b.y - a.y * b.x

    base = s.p2 - s.p1
    r = dot(p - s.p1, base) / norm(base)
    return s.p1 + base * r 


    return length(a - b)

    return abs( cross(l.p2 - l.p1, p - l.p1) / length(l.p2 - l.p1) )

    
    if (dot(s.p2 - s.p1, p - s.p1) < 0.0):
        return length(p - s.p1)
    if (dot(s.p1 - s.p2, p - s.p2) < 0.0):
        return length(p - s.p2)
    return getDistanceLP(s, p)



    return abs(dot(s1.p2 - s1.p1, s2.p2 - s2.p1))<EPS


    return abs(cross(s1.p2 - s1.p1, s2.p2 - s2.p1))<0




COUNTER_CLOCKWISE = 1;
CLOCKWISE = -1;
ONLINE_BACK = -2;
ONLINE_FRONT = 2;
ON_SEGMENT = 0;

    a = p1 - p0
    b = p2 - p0
    if (cross(a, b) > EPS):
        return COUNTER_CLOCKWISE
    if (cross(a, b) < -EPS):
        return CLOCKWISE
    if (dot(a, b) < -EPS):
        return ONLINE_BACK
    if (norm(a) < norm(b)):
        return ONLINE_FRONT
    
    return ON_SEGMENT;


    a = p1 - p0
    b = p2 - p0  
    tmp=cross(a,b)
    if tmp > EPS:
        return 1
    elif abs(tmp)<EPS and norm(a)<=norm(b):
        return 2  
    elif abs(tmp)<EPS and norm(a)>norm(b):
        return -2  
    else:
        return -1


    return p + (project(s, p) - p) * 2.0



    return intersectP4(s1.p1, s1.p2, s2.p1, s2.p2)


    if (intersectSG(s1, s2)):
        return 0.0
    return min(getDistanceSP(s1, s2.p1), getDistanceSP(s1, s2.p2),\
        getDistanceSP(s2, s1.p1), getDistanceSP(s2, s1.p2))

    return ccw(p1, p2, p3) * ccw(p1, p2, p4) <= 0 and \
            ccw(p3, p4, p1) * ccw(p3, p4, p2) <= 0


    base = s2.p2 - s2.p1;
    d1 = abs(cross(base, s1.p1 - s2.p1));
    d2 = abs(cross(base, s1.p2 - s2.p1));
    t = d1 / (d1 + d2);
    return s1.p1 + (s1.p2 - s1.p1) * t;
                                                                                                                                                       


q=int(input())
[MASK]
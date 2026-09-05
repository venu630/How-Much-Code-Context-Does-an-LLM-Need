import math

#点类

        self.x=x
        self.y=y
    
              ;
              
           
    #a: scalar
              
    #a: scalar
              
   
         
          
    
        if self.y-other.y==0:
             
        else:
             
            
            


# 线段类
        self.p1=p1
        self.p2=p2
          
          


        self.c=c
        self.r=r

             
             
   
    
#定义多边形
        self.ps=ps
        self.size=len(ps)
  
    #iter override 
           
        self.ps[i]=p               
           
    
        self.ps.insert(i,p)
        self.size+=1
        self.size-=1
         
        self.ps.sort()
        #self.ps.sort(key=attrgetter('y','x'))
         
         
        
         
          
    
      
       turtle.screensize(800,800,"black")
       #turtle.setup(width=0.9,height=0.9)
       turtle.title("Polygon convex hull")
       turtle.setworldcoordinates(-400,-400,400,400) 

       #print(turtle.screensize())
       #mywin = turtle.Screen()    
       #mywin.   
       t=turtle.Turtle() 
       #mywin=turtle.Screen()
       
       t.pencolor("red")
           t.goto(pt.x,pt.y)
           t.dot(10,'white')
       
 

#***************************点、向量****************************

#向量的模的平方
           


#向量P的长度
           


# 向量的(点)内积, dot(a,b)=|a|*|b|*cos(a,b) (从a,到b的角)
# =============================================================================
# r=dot(a,b),得到矢量a和b的点积，如果两个矢量都非零矢量  
# r<0：两矢量夹角为钝角； 
# r=0：两矢量夹角为直角； 
# r>0：两矢量夹角为锐角  
# =============================================================================
           



# =============================================================================
# # 向量的（叉）外积 cross(a,b)=|a||b|*sin(a,b) (从a,到b的角)由a,b构成的平行四边的面积
# r=cross(a,b),得到向量a和向量b的叉积  
# r>0：b在矢量a的逆时针方向；  
# r=0：a,b 平行共线；  
# r<0：b在向量a的顺时针方向 
# =============================================================================
           

# 点p在线段s上的投影
    base = s.p2 - s.p1
    r = dot(p - s.p1, base) / norm(base)
          


# 点a到点b的距离
       

# 线段l和点p的距离
                

#getDistanceLP(s3, p7)
    
#线段s与点p的距离
    if (dot(s.p2 - s.p1, p - s.p1) < 0.0):
           
    if (dot(s.p1 - s.p2, p - s.p2) < 0.0):
           
      

#print(getDistanceLP(s3, Point(5,5)))
#print(getDistanceSP(s3, Point(5,5)))


#*************************线段********************************/
# 线段s1，s2是否正交 <==> 内积为0
          


# 线段s1，s2是否平行 <==> 叉积为0
          




# 逆时针方向ccw（Counter-Clockwise）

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
           #共线，p2在p0p1的右延长线上
    elif abs(tmp)<EPS and norm(a)>norm(b):
           #共线，p2在p0p1的left延长线上    
    else:
         


#以线段s为对称轴与点p成线对称的点
            



#判断线段s1和s2是否相交
        


# 线段s1和线段s2的距离
    # 相交
    if (intersectSG(s1, s2)):
         
        
           

# 判断线段p1p2和线段p3p4是否相交
               
                    


# 线段s1与线段s2的交点
    base = s2.p2 - s2.p1;
    d1 = abs(cross(base, s1.p1 - s2.p1));
    d2 = abs(cross(base, s1.p2 - s2.p1));
    t = d1 / (d1 + d2);
           ;
                                                                                                                                                       



[MASK]
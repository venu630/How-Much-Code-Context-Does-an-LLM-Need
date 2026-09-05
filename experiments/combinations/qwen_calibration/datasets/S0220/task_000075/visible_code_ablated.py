import math
EPS=1e-10

#点类

        
        
    
              ;
              
           
    #a: scalar
              
    #a: scalar
              
   
         
          
    
             
             
            
            


# 线段类
        
        
          
          


        
        

             
             
   
    
#定义多边形
        
        
  
    #iter override 
           
                       
           
    
        self.ps.insert(i,p)
        
        
         
        self.ps.sort()
        #self.ps.sort(key=attrgetter('y','x'))
         
         
        
         
          
    
      
       turtle.screensize(800,800,"black")
       #turtle.setup(width=0.9,height=0.9)
       turtle.title("Polygon convex hull")
       turtle.setworldcoordinates(,,400,400) 

       #print(turtle.screensize())
       #mywin = turtle.Screen()    
       #mywin.   
        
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
        
           
          


# 点a到点b的距离
       

# 线段l和点p的距离
                

#getDistanceLP(s3, p7)
    
#线段s与点p的距离
           
           
      

#print(getDistanceLP(s3, Point(5,5)))
#print(getDistanceSP(s3, Point(5,5)))


#*************************线段********************************/
# 线段s1，s2是否正交 <==> 内积为0
          


# 线段s1，s2是否平行 <==> 叉积为0
          




# 逆时针方向ccw（Counter-Clockwise）
COUNTER_CLOCKWISE = 1;
CLOCKWISE = -1;
ONLINE_BACK = -2;
ONLINE_FRONT = 2;
ON_SEGMENT = 0;

        
        
         
         
         
         
    
     ;


        
          
    
         
           #共线，p2在p0p1的右延长线上
           #共线，p2在p0p1的left延长线上    
         


#以线段s为对称轴与点p成线对称的点
            



#判断线段s1和s2是否相交
        


# 线段s1和线段s2的距离
    # 相交
         
        
           

# 判断线段p1p2和线段p3p4是否相交
               
                    


# 线段s1与线段s2的交点
        ;
         ;
         ;
          ;
           ;
                                                                                                                                                       


q=int(input())
[MASK]
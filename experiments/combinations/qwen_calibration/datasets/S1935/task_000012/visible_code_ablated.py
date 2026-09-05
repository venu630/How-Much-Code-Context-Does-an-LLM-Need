"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0143
"""
    
            
            
            
            
        return Point(self.x+other.x,self.y+other.y)
        return Point(self.x-other.x,self.y-other.y)
        return Point(other*self.x,other*self.y)
        return Point(self.x/other,self.y/other)
            return self.y<other.y
            return self.x<other.x
            return True
            return False
        return self.x*self.x+self.y*self.y
        return sqrt(self.norm())
        
        
        [MASK]
        
        
        
        
        return s.p1+base*r
        
        return self+ (proj-self)*2
            return abs(self-s.p1)
            return abs(self-s.p2)
        return abs(Vector.cross(s.p2-s.p1,self-s.p1)/abs(s.p2-s.p1))
            
            
            
            
            
            
        return Vector(self.x+other.x,self.y+other.y)
        return Vector(self.x-other.x,self.y-other.y)
        return Vector(other*self.x,other*self.y)
        return Vector(self.x/other,self.y/other)
    @classmethod
        return a.x*b.x+a.y*b.y
    @classmethod
        return a.x*b.y-a.y*b.x
    @classmethod
        return abs(Vector.dot(a,b))<Vector.epsilon
    @classmethod
        return abs(Vector.cross(a,b))<Vector.epsilon
            
            
            
            
        
        
        return ans1<=0and ans2<=0
        
        
        
         
        return self.p1+ (self.p2-self.p1)*t
            return 0.0
        
        
        
        
        return min(d1,d2,d3,d4)
    @classmethod
        
        
        return Vector.is_orthogonal(a,b)
    @classmethod
        
        
        return Vector.is_parallel(a,b)
    pass
            
            
            
            
            
             
             
            return pr+e*base,pr-e*base
            
            
             
            
            
            
            return self.c+temp1,self.c+temp2
        
        
        
        
        
        
        return l1,l2,l3
        
         
        return sqrt(z* (z-a)*(z-b)*(z-c))
        
        
        
            return True
            return False
    input()
    for _ in range(n):
        input()
        
        
        
        
        
            print('OK')
            print('NG')
    main(sys.argv[1:])
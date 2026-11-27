from string import digits
import sys
readline = sys.stdin.readline
write = sys.stdout.write
      

      

            
              
        for i in range(q):
            for j in range(p):
                  
        return q, p, res

            
            
            
        assert     
          ;   
              
        for i in range(qa):
              
            for j in range(qb):
                  
                  
        return qa, qb, res

            
              
        for i in range(p0):
            for j in range(q0):
                    
        return p0, q0, res

            
              
        for i in range(p):
            for j in range(q):
                      
        return p, q, res

            
            
        if p0 == q0 == 1:
              
            if p1 == q1 == 1:
                  
                return 1, 1, [[k0*k1]]
            return emul(k0, m1)
        elif p1 == q1 == 1:
              
            return emul(k1, m0)

        assert   
              
        for i in range(p0):
            for j in range(q1):
                          
        return p0, q1, res

            
            
        assert       
              
        for i in range(p0):
            for j in range(q0):
                      
        return p0, q0, res

            
            
        assert       
              
        for i in range(p0):
            for j in range(q0):
                      
        return p0, q0, res

        nonlocal cur
           
          
          
        [MASK]
           
              
        for r0, c0, p, q, v in R:
            for i in range(p):
                for j in range(q):
                      
        return r, c, res

        nonlocal cur
          
        while S[cur] in digits:
                  
               
        return 1, 1, [[v]]

        nonlocal cur
          
        while S[cur] == "-":
              
               
          
        if c == "(":
               
              
               
        elif c == "[":
              
        elif c in digits:
              
        else:
              
               

        while S[cur] in "('":
            if S[cur] == "'":
                  
                while S[cur] == "'":
                      
                       
                if t:
                      
            else:
                   
                  
                   
                  
                   
                    
        return neg(r) if s else r

        nonlocal cur
          
        while S[cur] == "*":
               
              
               
        return r

        nonlocal cur
          
        while S[cur] in "+-":
              
               
              

            if op == "+":
                   
            else:
                   
        return r
    return expr()

      readline()
    if N == 0:
        return False
      
    for i in range(N):
           readline()
             
            
        for cs in v:
            write(" ".join(map(str, cs)))
            write("\n")
    write("-"*5)
    write("\n")
    return True
while solve():
    ...
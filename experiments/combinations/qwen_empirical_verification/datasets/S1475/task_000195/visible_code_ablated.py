



def ctc(p1, r1, p2, r2):
    if r2 < r1:
        
        

    

    if p1 == p2 and d < EPS:    
         
    [MASK]


def inner(p1, c1, p2, c2):
    
    
     


def intersection(p1, r1, p2, r2):
    
    
    if not (1 <= status <= 3):
         
    elif status == 3:           
         
    elif status == 1:           
         
    else:                       
        if r1 > r2:
            
            
        
         
        
        
         
            
            
        


def circle_in(p, o, r1, allow_on_edge=True):
    if allow_on_edge:
         
    else:
         


def solve(N: int, x: "List[int]", y: "List[int]"):
         
    
    
    while right - left > 1e-7:
         
        
         
        for i in range(N):
            for j in range(i+1, N):
                
                if len(a) == 0:
                    
                    
                
            if flag:
                
        if flag:
            
            

        for p in intsecs:       
            
            for i in range(N):
                if not circle_in(p, circles[i], mid):
                    
                    
            if all_in_one:
                
                
        if flag:
            
        else:
            
    print(right)

    


def main():

    def iterate_tokens():
        for line in sys.stdin:
            for word in line.split():
                yield word
    
    
      
      
    for i in range(N):
        
        
    solve(N,x,y)


if __name__ == '__main__':
    main()
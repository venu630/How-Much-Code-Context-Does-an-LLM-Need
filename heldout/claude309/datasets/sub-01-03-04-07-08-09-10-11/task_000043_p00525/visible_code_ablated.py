        
         
        
        while i:
            
            
        self.__add(i,)
        self.__add(i,1)
        
        
        
        while l < r:
                
                
                
                
            
            
         
        
        
        [MASK]
         
        
         
          
        
        
        while l < r:
                
                
                
                
            
            
        self.__force(i)
        
        self.__force(i)
        while self.dat[i] >= 0:
            
         
        
        
                
                
                
                
             
         
        
        while i:
                 
            
         
            
        
        
        for j in range(int(math.log(i, 2)), 0, -1):
                
                
        
f = sys.stdin
w,h,n=map(int,f.readline().split())
abcd = [[0,0,0,h],[w,0,w,h],[0,0,w,0]] + [list(map(int,line.split())) for line in f] + [[0,h,w,h]]
    
    while l != r:
         
            
            
     
x_set = sorted({abcdi[0] for abcdi in abcd} | {abcdi[2] for abcdi in abcd})
action = []
VERTICAL_LINE_TOP,HORIZONTAL_LINE,VERTICAL_LINE_BOTTOM = 0,1,2
for a,b,c,d in abcd:
    
    
        action.append((VERTICAL_LINE_TOP,a,b,))
        action.append((VERTICAL_LINE_BOTTOM,a,d,))
        action.append((HORIZONTAL_LINE,a,b,c))
action.sort(key=itemgetter(2,0))
ret = 0
vertical_line = segmentTree(len(x_set))
segment_no = delay_force_union_find(len(x_set))
for action_type,x1,y1,x2 in action:
        vertical_line.add(x1)
        
        segment_no.union(left_line,x1)
        
            
        
        segment_no.mark_delay(x1,x2)
        
            
        vertical_line.delete(x1)
print(ret - 1)
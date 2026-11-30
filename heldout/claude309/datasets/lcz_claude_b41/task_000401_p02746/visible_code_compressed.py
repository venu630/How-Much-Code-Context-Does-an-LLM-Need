# ... 






def cmb(n, r, p):

    # ... 

 

#a = list(map(int, input().split()))
 

n = int(input())
 

for k in range(n):
        

    a = list(map(int, input().split()))
    ac = []

    # ... 

    t = [[0 for i in range(30)] for j in range(4)]
         

    # ... 

    for i in range(30):
        if(t[0][29-i] != t[2][29-i]):
            cor1 = -1
            break
        else:
            if(t[0][29-i] == 1):
                cor1 = 29-i
                break
    cor2 = -1
    for i in range(30):
        if(t[1][29-i] != t[3][29-i]):
            cor2 = -1
            break
        else:
            if(t[1][29-i] == 1):
                cor2 = 29-i
                break
    
    
    
    if(cor1>=cor2 and cor1>=0):
        base = 3**cor1
        x1 = ac[0]%base
        x2 = ac[2]%base
        xdist = min(base+1-x1 + base+1-x2, x1+1 + x2+1)
        ydist = abs(ac[1]-ac[3])
        #print(xdist,ydist)
        print(int(0.01+xdist+ydist))
        
    [MASK]
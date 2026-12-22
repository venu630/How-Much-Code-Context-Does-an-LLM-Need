import math
import sys

def getinputdata():

    array_result = []
    
    data = input()

    
    array_result.append(data.split(" "))

    flg = 1

    try:


        [MASK]
    finally:


        return array_result





arr_data = getinputdata()

k = int(arr_data[0][0])

s = int(arr_data[0][1])



cnt = 0
    
x = 0
while x <= k:

    if x>s:
        
        break
        
    y = 0
    while y<=k:
        
        if y>s:
        
            break
        
        z=0
        while z<=k:
    
            
            if z>s:
                
                break
            
            if x + y + z == s:
                
                cnt += 1
        
            z+=1
            
        y+=1
    
    x+=1

print(cnt)
    
    



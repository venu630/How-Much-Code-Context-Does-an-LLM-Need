import math

h,w,k= map(int, input().split())
sn = [[-1 for i in range(h)] for i in range(w)]
for y in range(0,h):
      input()
    for x in range(0,w):
          
          


def countWhite(lineh, linew):
    global w,h,k,sn_count

    
    
    for areaw in range(0, len(linew) + 1):
          
        if  areaw < len(linew):
              
        else:
              
        for areah in range(0, len(lineh) + 1):
              
            if  areah < len(lineh):
                  
            else:
                  


              
            for x in range (x_from,x_to):
                for y in range (y_from,y_to):
                      
                    if count > k:
                        return False
        
    return True


def getLines(count,line_max,range_from=1):
      
    if count == 0:
        return [[]]
    for i in range(range_from,line_max+1):
          
        datas.append(i)
        [MASK]
        if len(datas) == count:
            ret.append(datas)

    return ret

if countWhite([],[]):
    print(0)
    exit()

area_count_min = math.ceil(sum_white / k)

def setNextLineCount():
    global linew_count,lineh_count,line_count,area_count_min
      
    while area_count < area_count_min:
          
          
        if lineh_count < 0:
              
            if line_count >= 9:
                  
                    
            else:
                  
                  
             

not_find_flg = True
line_count = lineh_count = linew_count =0
setNextLineCount()
while not_find_flg:
      
      
    for lineh in linehs:
          
        for linew in linews:
            if countWhite(lineh,linew):
                  
                  
                break
        if break2_flg:
            break

    if not_find_flg:
        setNextLineCount()

print(line_count)
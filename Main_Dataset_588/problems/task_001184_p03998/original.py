import math
import sys

def getinputdata():

    # 配列初期化
    array_result = []
    
    data = input()

    
    array_result.append(data.split(" "))

    flg = 1

    try:


        while flg:

            data = input()

            array_temp = []

            if(data != ""):
                
                array_result.append(data.split(" "))

                flg = 1

            else:

                flg = 0
    finally:


        return array_result

arr_data = getinputdata()

sa = arr_data[0][0]
sb = arr_data[1][0]
sc = arr_data[2][0]

flg = 1

chkflg = True
    
while chkflg:
    
    if flg == 1:

        sa = sa.replace(sa[0], "", 1)
        
        if sa == "":
        
            chkflg = False
        
        else:
            if sa[0] == "a":
                flg = 1  
            elif sa[0] == "b":
                flg = 2
            elif sa[0] == "c":
                flg = 3
        
    elif flg == 2:
        
        sb = sb.replace(sb[0], "", 1)

        if sb == "":
        
            chkflg = False
        
        else:

            if sb[0] == "a":
                flg = 1  
            elif sb[0] == "b":
                flg = 2
            elif sb[0] == "c":
                flg = 3

        
    elif flg == 3:
        
        sc = sc.replace(sc[0], "", 1)
        
        if sc == "":
        
            chkflg = False
        
        else:

            if sc[0] == "a":
                flg = 1  
            elif sc[0] == "b":
                flg = 2
            elif sc[0] == "c":
                flg = 3

        
#print("A" if flg==1 else "B" if flg==2 else "C")

if flg==1:
    
    print("A")
    
elif flg==2:
    print("B")
    
elif flg==3:
    print("C")
        
# -*- coding: utf-8 -*-
import math

h,w,k= map(int, input().split())
sn = [[-1 for i in range(h)] for i in range(w)]
for y in range(0,h):
    tmp = input()
    for x in range(0,w):
        sn[x][y] = int(tmp[x:x+1])
        sum_white = sn[x][y]

#sn_count = [[[[-1 for i in range(h)] for i in range(w)] for i in range(h)] for i in range(w)]

# ... 


 

def getLines(count,line_max,range_from=1):

    ret = []
    if count == 0:
        return [[]]
    for i in range(range_from,line_max+1):
        datas = []
        datas.append(i)
        [MASK]

    # ... 

    return ret
 
if countWhite([],[]):

    # ... 


 
def setNextLineCount():
    global linew_count,lineh_count,line_count,area_count_min
    area_count = 0
    while area_count < area_count_min:
        linew_count += 1
        lineh_count -= 1
        if lineh_count < 0:
            line_count += 1
            if line_count >= 9:
                # H<=10なので

                # ... 
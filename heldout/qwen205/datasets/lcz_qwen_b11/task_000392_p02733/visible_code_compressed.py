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


 
def countWhite(lineh, linew):
    global w,h,k,sn_count
 

    # ... 

            # キャッシュを参照
            #if sn_count[x_from][y_from][x_to-1][y_to-1] >= 0:
            #    if sn_count[x_from][y_from][x_to-1][y_to-1] > k:
            #        return False
            #    else:
            #        continue
 

            # 数え上げる
            count = 0
            for x in range (x_from,x_to):
                for y in range (y_from,y_to):
                    count += sn[x][y]
                    #sn_count[x_from][y_from][x_to-1][y_to-1] = count
                    if count > k:
                        return False
        # 上からに戻す

    # ... 


 

def getLines(count,line_max,range_from=1):

    ret = []
    if count == 0:
        return [[]]
    for i in range(range_from,line_max+1):
        datas = []
        datas.append(i)
        [MASK]

        if len(datas) == count:
            ret.append(datas)
 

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

                lineh_count = 9
                linew_count = line_count - lineh_count
            else:
                lineh_count = line_count
                linew_count = 0
        area_count = (lineh_count +1) * (linew_count+1)
 

                # ... 

        for linew in linews:
            if countWhite(lineh,linew):
                not_find_flg = False
                break2_flg = True
                break
        if break2_flg:
            break
 

    if not_find_flg:
        # ラインの数の調整
        setNextLineCount()
 

print(line_count)
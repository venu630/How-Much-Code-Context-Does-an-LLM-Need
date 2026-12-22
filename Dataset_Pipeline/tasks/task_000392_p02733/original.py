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

    x_to=0
    y_to=0
    for areaw in range(0, len(linew) + 1):
        x_from = x_to
        if  areaw < len(linew):
            x_to = linew[areaw]-1
        else:
            x_to = w
        for areah in range(0, len(lineh) + 1):
            y_from = y_to
            if  areah < len(lineh):
                y_to = lineh[areah]-1
            else:
                y_to = h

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
        y_to=0
    return True


def getLines(count,line_max,range_from=1):
    ret = []
    if count == 0:
        return [[]]
    for i in range(range_from,line_max+1):
        datas = []
        datas.append(i)
        while len(datas) != count:
            lines = getLines(count-1,line_max,i+1)
            if len(lines) > 0:
                for line in lines:
                    tmp = datas[:]
                    tmp.extend(line)
                    if(len(tmp) == count):
                        ret.append(tmp)
                break
            else:
                #
                break
        if len(datas) == count:
            ret.append(datas)

    return ret

if countWhite([],[]):
    print(0)
    exit()

# 一番効率的にわけたとしても以下の数だけエリアが必要
area_count_min = math.ceil(sum_white / k)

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

not_find_flg = True
line_count = lineh_count = linew_count =0
setNextLineCount()
while not_find_flg:
    linehs = getLines(lineh_count,h-1)
    linews = getLines(linew_count,w-1)
    for lineh in linehs:
        break2_flg = False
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

# -*- coding: utf-8 -*-
import math

h,w,k= map(int, input().split())
sn = [[-1 for i in range(h)] for i in range(w)]
    tmp = input()
        sn[x][y] = int(tmp[x:x+1])
        sum_white = sn[x][y]

#sn_count = [[[[-1 for i in range(h)] for i in range(w)] for i in range(h)] for i in range(w)]

def countWhite(lineh, linew):
    global w,h,k,sn_count

    x_to=0
    y_to=0
        x_from = x_to
        if  areaw < len(linew):
            x_to = linew[areaw]-1
        else:
            x_to = w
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
        datas = []
        datas.append(i)
        [MASK]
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
    linehs = getLines(lineh_count,h-1)
    linews = getLines(linew_count,w-1)
        break2_flg = False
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
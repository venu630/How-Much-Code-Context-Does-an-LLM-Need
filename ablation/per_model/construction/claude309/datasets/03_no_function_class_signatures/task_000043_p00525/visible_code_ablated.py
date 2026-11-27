import math
        self.pad = 2 ** math.ceil(math.log(n, 2))
        self.bit = [0] * self.pad * 2

        i += self.pad
        while i:
            self.bit[i] += v
            i >>= 1        
        self.__add(i,-1)
        self.__add(i, 1)

        l += self.pad
        r += self.pad
        ret = 0
        while l < r:
            if r & 1:
                r -= 1
                ret += self.bit[r]
            if l & 1:
                ret += self.bit[l]
                l += 1
            l >>= 1
            r >>= 1
        return ret
    # rの左直近で立つbitのindexを返す
        l = self.pad
        r += self.pad
        [MASK]
        return 0
        self.pad = 2 ** math.ceil(math.log(n, 2))
        self.delay = [0] * self.pad * 2
        self.dat = [-1] * (n + 1)
        l += self.pad
        r += self.pad
        while l < r:
            if r & 1:
                r -= 1
                self.delay[r] = 1
            if l & 1:
                self.delay[l] = 1
                l += 1
            l >>= 1
            r >>= 1
        self.__force(i)
        self.dat[i] = v
        self.__force(i)
        while self.dat[i] >= 0:
            i = self.dat[i]
        return i
        s1 = self.find(a)
        s2 = self.find(b)
        if s1 != s2:
            if self.dat[s1] >= self.dat[s2]:
                # 小さいほうが個数が多い
                self.dat[s1] += self.dat[s2]
                self.dat[s2] = s1
            else:
                self.dat[s2] += self.dat[s1]
                self.dat[s1] = s2
            return True
        return False
    
        i += self.pad
        while i:
            if self.delay[i]:
                return True
            i >>= 1
        return False
        if not self.__is_marked(i):
            return
        self.dat[i] = -1
        i += self.pad
        for j in range(int(math.log(i, 2)), 0, -1):
            if self.delay[i >> j]:
                self.delay[i >> j] = 0
                self.delay[(i >> j) * 2] = self.delay[(i >> j) * 2 + 1] = 1
        self.delay[i] = 0

import sys
f = sys.stdin
w,h,n = map(int,f.readline().split())
abcd = [[0,0,0,h],[w,0,w,h],[0,0,w,0]] + [list(map(int,line.split())) for line in f] + [[0,h,w,h]]#a<=c and b<=d is True ※問の条件

# X軸を圧縮
    l,r = 0,len(a)-1    
    while l != r:
        m = (l + r) // 2
        if a[m] < v:
            l = m + 1
        else:
            r = m
    return l
x_set = sorted({abcdi[0] for abcdi in abcd} | {abcdi[2] for abcdi in abcd})
action = []
VERTICAL_LINE_TOP,HORIZONTAL_LINE,VERTICAL_LINE_BOTTOM = 0,1,2
for a,b,c,d in abcd:
    a = bisect(x_set,a) #X座標圧縮
    c = bisect(x_set,c)
    if a == c:
        action.append((VERTICAL_LINE_TOP,a,b,-1))
        action.append((VERTICAL_LINE_BOTTOM,a,d,-1))
    else:
        action.append((HORIZONTAL_LINE,a,b,c))
    
# 2:Y座標でソート,0:action_typeでソート
from operator import itemgetter
action.sort(key=itemgetter(2,0))
ret = 0
vertical_line = segmentTree(len(x_set))
segment_no = delay_force_union_find(len(x_set))
for action_type,x1,y1,x2 in action:
    if action_type == VERTICAL_LINE_TOP:
        vertical_line.add(x1)
        left_line = vertical_line.lower_bound(x1)
        segment_no.union(left_line,x1)
    elif action_type == HORIZONTAL_LINE:
        count = vertical_line.crossing(x1,x2 + 1)
        if count < 2:
            continue
        ret += count - 1
        segment_no.mark_delay(x1, x2)
    else:
        left_line = vertical_line.lower_bound(x1)
        if segment_no.union(left_line,x1):
            ret -= 1
        vertical_line.delete(x1)
print(ret - 1)
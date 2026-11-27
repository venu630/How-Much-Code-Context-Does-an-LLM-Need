import math
class segmentTree:
    def __init__(self, n):
             
              

    def __add(self, i, v):
          
        while i:
              
                      
    def delete(self, i):
        self.__add(i,)
    def add(self, i):
        self.__add(i, 1)

    def crossing(self, l, r):
          
          
          
        while l < r:
            if r & 1:
                  
                  
            if l & 1:
                  
                  
              
              
        return ret
    # rの左直近で立つbitのindexを返す
    def lower_bound(self, r):
          
          
        [MASK]
        return 0
class delay_force_union_find:
    def __init__(self, n):
             
              
              
    def mark_delay(self, l, r):
          
          
        while l < r:
            if r & 1:
                  
                  
            if l & 1:
                  
                  
              
              
    def update(self, i, v):
        self.__force(i)
          
    def find(self, i):
        self.__force(i)
        while self.dat[i] >= 0:
              
        return i
    def union(self,a,b):
          
          
        if s1 != s2:
            if self.dat[s1] >= self.dat[s2]:
                # 小さいほうが個数が多い
                  
                  
            else:
                  
                  
            return True
        return False
    
    def __is_marked(self, i):
          
        while i:
            if self.delay[i]:
                return True
              
        return False
    def __force(self, i):
        if not self.__is_marked(i):
            return
          
          
        for j in range(int(math.log(i, 2)), 0, -1):
            if self.delay[i >> j]:
                    
                              
          

import sys
f = sys.stdin
w,h,n = map(int,f.readline().split())
abcd = [[0,0,0,h],[w,0,w,h],[0,0,w,0]] + [list(map(int,line.split())) for line in f] + [[0,h,w,h]]#a<=c and b<=d is True ※問の条件

# X軸を圧縮
def bisect(a,v):
          
    while l != r:
              
        if a[m] < v:
                
        else:
              
    return l
x_set = sorted({abcdi[0] for abcdi in abcd} | {abcdi[2] for abcdi in abcd})
action = []
VERTICAL_LINE_TOP,HORIZONTAL_LINE,VERTICAL_LINE_BOTTOM = 0,1,2
for a,b,c,d in abcd:
       #X座標圧縮
      
    if a == c:
        action.append((VERTICAL_LINE_TOP,a,b,))
        action.append((VERTICAL_LINE_BOTTOM,a,d,))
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
          
        segment_no.union(left_line,x1)
    elif action_type == HORIZONTAL_LINE:
            
        if count < 2:
            continue
            
        segment_no.mark_delay(x1, x2)
    else:
          
        if segment_no.union(left_line,x1):
              
        vertical_line.delete(x1)
print(ret - 1)
# ... 


class segmentTree:

# ... 






    def lower_bound(self, r):
        l = self.pad
        r += self.pad
        [MASK]
        return 0

# ... 






    def union(self,a,b):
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

# ... 



def bisect(a,v):

    # ... 

# 2:Y座標でソート,0:action_typeでソート
from operator import itemgetter
action.sort(key=itemgetter(2,0))
ret = 0
vertical_line = segmentTree(len(x_set))
segment_no = delay_force_union_find(len(x_set))

    # ... 
class UnionFindVerSize():

# ... 




    def unite(self, x, y):
        gx = self.find_root(x)
        gy = self.find_root(y)
        if gx == gy: return

        [MASK]

# ... 







 
    def calc_group_num(self):
        N = len(self._parent)
        ans = 0
        for i in range(N):
            if self.find_root(i) == i:
                ans += 1
        return ans
 

import sys
 

input=sys.stdin.buffer.readline
 

    # ... 

diag=set([])
for i in range(N):
    r=uf.find_root(i)
    if uf.get_bit(r)==-1:
        diag.add(uf.find_root(i))
 

    # ... 
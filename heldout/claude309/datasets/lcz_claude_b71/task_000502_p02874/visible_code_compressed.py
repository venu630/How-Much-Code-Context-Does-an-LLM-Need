# ... 










class SegmentTree:

# ... 





    def get(self, a, b = None):
        if b is None:
            b = a + 1
        l, r = a + self.size, b + self.size
        res = None
        [MASK]
        return res


def solve():

    # ... 

        if left[0] >= left[1]:
            if right[0] >= right[1]:
                s = 0
            else:
                s = max(0,right[1]-right[0]+1)
        else:
            if right[0] >= right[1]:
                s = max(0,left[1]-left[0]+1)
            else:
                s = 0
        mid = [lmax.get(l,r+1),rmin.get(l,r+1)]
        s += max(0,mid[1]-mid[0]+1)
        if ans < s:
            ans = s
    print(ans)
    return
 

#Solve
if __name__ == "__main__":
    solve()
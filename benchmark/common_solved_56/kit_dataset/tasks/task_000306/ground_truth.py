        if self._size[gx] < self._size[gy]:
            self._parent[gx] = gy
            self._size[gy] += self._size[gx]
            if self.bit[gy]==-1:
                self.bit[gy]=self.bit[gx]
            elif self.bit[gx]!=-1 and self.bit[gx]!=self.bit[gy]:
                self.ans=0
        else:
            self._parent[gy] = gx
            self._size[gx] += self._size[gy]
            if self.bit[gx]==-1:
                self.bit[gx]=self.bit[gy]
            elif self.bit[gy]!=-1 and self.bit[gy]!=self.bit[gx]:
                self.ans=0

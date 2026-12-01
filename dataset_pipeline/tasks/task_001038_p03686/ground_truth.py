        while 0 < i:
            i = (i - 1) // 2
            d1 = self.dat[i * 2 + 1]
            d2 = self.dat[i * 2 + 2]
            if d1 <= d2:
                self.dat[i] = d1
                self.pos[i] = self.pos[i * 2 + 1]
            else:
                self.dat[i] = d2
                self.pos[i] = self.pos[i * 2 + 2]

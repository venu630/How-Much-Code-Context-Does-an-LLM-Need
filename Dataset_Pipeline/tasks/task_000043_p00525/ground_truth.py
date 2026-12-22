        while l < r:
            if r & 1:
                r -= 1
                if self.bit[r]:
                    while r < self.pad:
                        r <<= 1
                        if self.bit[r + 1]:
                            r += 1
                    return r - self.pad
            if l & 1:
                l += 1            
            l >>= 1
            r >>= 1

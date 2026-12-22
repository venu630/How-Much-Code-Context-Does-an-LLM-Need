        while a < b:
            if a & 1:
                if self.st[a] <= s:
                    s = self.st[a]
                    idx = self.st_idx[a]
                a += 1
            a >>= 1
            if not b & 1:
                if self.st[b] <= s:
                    s = self.st[b]
                    idx = self.st_idx[b]
                b -= 1
            b >>= 1

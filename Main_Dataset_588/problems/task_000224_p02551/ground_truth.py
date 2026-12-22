        while start < stop:
            if start & 1:
                self._lazy[start] = self._func(self._lazy[start], value)
                self.data[start] = self._func(self.data[start], value)
                start += 1
            if stop & 1:
                stop -= 1
                self._lazy[stop] = self._func(self._lazy[stop], value)
                self.data[stop] = self._func(self.data[stop], value)
            start >>= 1
            stop >>= 1

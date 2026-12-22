        for r in uf.roots():
            try:
                if uf.same(god, r):
                    continue
                uf.union(god, r)
            except:
                return
            try:
                yield next(c)
                yield next(aa[r])
            except StopIteration:
                raise Impossible
            try:
                c = merge(c, aa[r])
            except:
                return

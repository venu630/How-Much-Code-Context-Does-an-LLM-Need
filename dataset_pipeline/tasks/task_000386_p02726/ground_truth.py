        while q:
            q2 = []
            for u in q:
                if u > src:
                    result[step] += 1
                if u > 1 and u - 1 not in seen:
                    seen.add(u - 1)
                    q2.append(u - 1)
                if u < n and u + 1 not in seen:
                    seen.add(u + 1)
                    q2.append(u + 1)
                if u == x and y not in seen:
                    seen.add(y)
                    q2.append(y)
                if u == y and x not in seen:
                    seen.add(x)
                    q2.append(x)
            q = q2
            step += 1

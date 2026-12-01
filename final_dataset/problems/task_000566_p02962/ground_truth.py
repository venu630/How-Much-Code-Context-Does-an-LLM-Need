            while not t[(k) % lent] in check[(i + k) % lens]:
                check[(i + k) % lens].append(t[(k) % lent])
                k += 1
                if s[(i + k) % lens] == t[(k) % lent]:
                    continue
                ans = max(ans, k // lent)
                break
            else:
                if t[(k) % lent] in check[(i + k) % lens]:
                    print(-1)
                    return

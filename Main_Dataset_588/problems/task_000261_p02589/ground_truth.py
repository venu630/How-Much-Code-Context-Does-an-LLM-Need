            while shortest > l:
                next = shortest - 1
                for k in table[shortest]:
                    v = table[shortest][k]
                    k1 = k[0] + k[2:]
                    table[next][k1] = table[next][k1].union(v)
                    k2 = k[1:]
                    table[next][k2] = table[next][k2].union(v)
                shortest = next
                debug(": table[next]", table[next])

    if counter[c] & 1:
        if counts[n] <= counter[c] // 2:
            ls.append(c)
            invs += len(rs) + len(mid)
        elif counts[n] == counter[c] // 2 + 1:
            mid.append(c)
            invs += len(rs)
        else:
            rs.append(c)
    else:
        if counts[n] <= counter[c] // 2:
            ls.append(c)
            invs += len(rs) + len(mid)
        else:
            rs.append(c)

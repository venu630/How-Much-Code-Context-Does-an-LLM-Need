        for q in qa:
            if q == 'L++':
                l += 1
            elif q == 'L--':
                l -= 1
            elif q == 'R++':
                r += 1
            else:
                r -= 1
            rs.add((l,r))

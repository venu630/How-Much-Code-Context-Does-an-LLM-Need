    while (True):

        # Add current point to result
        hull.append(p)
        q = (p + 1) % n

        for i in range(n):

            # If i is more counterclockwise
            # than current q, then update q
            if (orientation(points[p],
                            points[i], points[q]) == 2):
                q = i
        p = q

        # While we don't come to first point
        if (p == l):
            break

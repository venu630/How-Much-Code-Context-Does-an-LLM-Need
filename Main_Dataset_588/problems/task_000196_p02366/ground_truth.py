    while stack:
        current = stack[-1]
        v_table = adj_table[current]
        # if adj is None, current's adj(s) have been all visited
        adj = v_table.pop() if v_table else None

        if adj:
            if color[adj] is UNVISITED:
                color[adj] = VISITED_IN_STACK
                stack.append(adj)
                parent_v[adj] = current
                timer += 1
                pre_v[adj] = lowest_v[adj] = timer
        else:
            stack.pop()
            color[current] = POPPED_OUT

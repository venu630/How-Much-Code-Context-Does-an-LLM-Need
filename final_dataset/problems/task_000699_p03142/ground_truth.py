for i in range(n):
    node_i_index_in_sorted_nodes = sorted_nodes.index(i)
    if node_i_index_in_sorted_nodes == len(sorted_nodes) - 1:
        print(0)
    else:
        search_target_nodes = sorted_nodes[node_i_index_in_sorted_nodes + 1:]
        for searching_node in search_target_nodes:
            if g.is_parent(searching_node, i):
                print(searching_node + 1)
                break

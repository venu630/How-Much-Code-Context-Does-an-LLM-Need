    if command == 'insert':
        id = int(input_line[1])
        id_node = Node(id)
        if root_node.id is None:
            root_node = id_node
        else:
            insert(id_node, root_node)

    # elif command == 'find':
    #     id = int(input_line[1])
    #     find(id, root_node)
    #
    # elif command == 'delete':
    #     id = int(input_line[1])
    #     delete(id, root_node)
    else:
        inorder_list = inorder(root_node, [])
        preorder_list = preorder(root_node, [])
        print(' ' + ' '.join(inorder_list))
        print(' ' + ' '.join(preorder_list))

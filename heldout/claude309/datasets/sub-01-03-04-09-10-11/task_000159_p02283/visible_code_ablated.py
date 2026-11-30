        self.id=None
        self.id=id
        self.parent=NullNode()
        self.left=NullNode()
        self.right=NullNode()
        out_list.append(str(node.id))
        out_list=preorder(node.left,out_list)
        out_list=preorder(node.right,out_list)
    return out_list
        out_list=inorder(node.left,out_list)
        out_list.append(str(node.id))
        out_list=inorder(node.right,out_list)
    return out_list
    temp_node_parent=root_node.parent
    temp_node=root_node
    while temp_node.id is not None:
        temp_node_parent=temp_node
            temp_node=temp_node.left
            temp_node=temp_node.right
    node.parent=temp_node_parent
        temp_node_parent.left=node
        temp_node_parent.right=node
n=int(input())
input_lines=sys.stdin.readlines()
root_node = NullNode()
for i in range(n):
    input_line=input_lines[i].split()
    command=input_line[0]
    [MASK]
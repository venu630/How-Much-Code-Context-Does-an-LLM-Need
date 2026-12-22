            if key < node.key:
                node = node._replace(left=_delete(node.left))
            elif key > node.key:
                node = node._replace(right=_delete(node.right))
            else:  # node.key == key
                if node.left is None:
                    node = node.right
                elif node.right is None:
                    node = node.left
                else:
                    if node.left.priority > node.right.priority:
                        node = _delete(self._rotate_right(node))
                    else:
                        node = _delete(self._rotate_left(node))

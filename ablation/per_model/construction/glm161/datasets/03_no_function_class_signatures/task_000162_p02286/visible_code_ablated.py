import sys
from collections import namedtuple


Node = namedtuple('Node', ['key', 'priority', 'left', 'right'])


    MAX_KEY = 2000000000
    MAX_PRIORITY = 2000000000

        self.root = None

            if node is None:
                return Node(key, priority, None, None)
            if key < node.key:
                node = node._replace(left=_insert(node.left))
                if node.priority < node.left.priority:
                    node = self._rotate_right(node)
            elif key > node.key:
                node = node._replace(right=_insert(node.right))
                if node.priority < node.right.priority:
                    node = self._rotate_left(node)
            else:  # node.key == key
                pass
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
            return node

        self.root = _insert(self.root)

            if node is None:
                return None
            [MASK]
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
            return node

        self.root = _delete(self.root)

            if node is None:
                return False
            if key < node.key:
                return _find(node.left)
            elif key > node.key:
                return _find(node.right)
            else:
                return True

        return _find(self.root)

            if node is not None:
                yield from _inorder(node.left)
                yield node
                yield from _inorder(node.right)
        return _inorder(self.root)

            if node is not None:
                yield node
                yield from _preorder(node.left)
                yield from _preorder(node.right)
        return _preorder(self.root)

            if node is not None:
                yield from _postorder(node.left)
                yield from _postorder(node.right)
                yield node
        return _postorder(self.root)

        assert node.right is not None
        top = node.right
        node = node._replace(right=top.left)
        top = top._replace(left=node)
        return top

        assert node.left is not None
        top = node.left
        node = node._replace(left=top.right)
        top = top._replace(right=node)
        return top

        if node is None:
            return True
        key, priority, left, right = node
        return ((left is None or priority > left.priority)
                and (right is None or priority > right.priority))

        if node is None:
            return True
        key, priority, left, right = node
        return ((left is None or key > left.key)
                and (right is None or key < right.key))

            if node is None:
                return ''
            else:
                k, p, l, r = node
                return '({}[{}/{}]{})'.format(_str(l), k, p, _str(r))
        return _str(self.root)


    input()
    tree = Treap()

    for line in sys.stdin:
        if line.startswith('insert'):
            key, priority = [int(i) for i in line[7:].split()]
            tree.insert(key, priority)
        elif line.startswith('find'):
            if tree.find(int(line[5:])):
                print("yes")
            else:
                print("no")
        elif line.startswith('delete'):
            tree.delete(int(line[7:]))
        elif line.startswith('print'):
            print(' {}'.format(' '.join([str(n.key) for n
                                         in tree.inorder()])))
            print(' {}'.format(' '.join([str(n.key) for n
                                         in tree.preorder()])))
        else:
            raise ValueError('invalid command')
        # print(tree)


if __name__ == '__main__':
    run()
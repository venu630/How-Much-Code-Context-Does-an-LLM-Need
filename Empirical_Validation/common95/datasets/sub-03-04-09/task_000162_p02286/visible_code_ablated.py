import sys
from collections import namedtuple


Node = namedtuple('Node', ['key', 'priority', 'left', 'right'])


    MAX_KEY = 2000000000
    MAX_PRIORITY = 2000000000

        self.root = None

                return Node(key, priority, None, None)
                node = node._replace(left=_insert(node.left))
                    node = self._rotate_right(node)
                node = node._replace(right=_insert(node.right))
                    node = self._rotate_left(node)
            
                pass
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
            return node

        self.root = _insert(self.root)

                return None
            [MASK]
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
            return node

        self.root = _delete(self.root)

                return False
                return _find(node.left)
                return _find(node.right)
                return True

        return _find(self.root)

                yield from _inorder(node.left)
                yield node
                yield from _inorder(node.right)
        return _inorder(self.root)

                yield node
                yield from _preorder(node.left)
                yield from _preorder(node.right)
        return _preorder(self.root)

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

            return True
        key, priority, left, right = node
        return ((left is None or priority > left.priority)
                and (right is None or priority > right.priority))

            return True
        key, priority, left, right = node
        return ((left is None or key > left.key)
                and (right is None or key < right.key))

                return ''
                k, p, l, r = node
                return '({}[{}/{}]{})'.format(_str(l), k, p, _str(r))
        return _str(self.root)


    input()
    tree = Treap()

    for line in sys.stdin:
            key, priority = [int(i) for i in line[7:].split()]
            tree.insert(key, priority)
                print("yes")
                print("no")
            tree.delete(int(line[7:]))
            print(' {}'.format(' '.join([str(n.key) for n
                                         in tree.inorder()])))
            print(' {}'.format(' '.join([str(n.key) for n
                                         in tree.preorder()])))
            raise ValueError('invalid command')


    run()
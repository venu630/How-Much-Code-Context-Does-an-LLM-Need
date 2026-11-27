#!/usr/bin/env python3
# CGL_6_A: Segment Set - Segment Intersections: Manhattan Geometry

from enum import IntEnum


    ADD = 1
    SEARCH = 2
    REMOVE = 3


    BLACK = 0
    RED = 1

    @staticmethod
        return [Color.RED, Color.BLACK][c.value]


    __slots__ = ('value', 'left', 'right', 'color', 'valid')

        self.value = value
        self.left = Leaf
        self.right = Leaf
        self.color = Color.RED
        self.valid = True

        self.color = Color.flip(self.color)

        return self.color == Color.RED

        return ('(' + str(self.left) + ', '
                + str(self.value) + ', ' + str(self.right) + ')')


        self.value = None
        self.left = None
        self.right = None
        self.color = None
        self.valid = False

        pass

        return False

        return 'Leaf'


Leaf = LeafNode()


        self.root = Leaf

            if node is Leaf:
                node = Node(value)
            if node.value > value:
                node.left = _add(node.left)
            elif node.value < value:
                node.right = _add(node.right)
            else:
                if not node.valid:
                    node.valid = True

            node = self._balance(node)
            return node

        self.root = _add(self.root)
        self.root.color = Color.BLACK

        if node.right.is_red() and not node.left.is_red():
            node = self._rotate_left(node)
        if node.left.is_red() and node.left.left.is_red():
            node = self._rotate_right(node)
        if node.left.is_red() and node.right.is_red():
            node = self._flip_colors(node)
        return node

        x = node.right
        node.right = x.left
        x.left = node
        x.color = node.color
        node.color = Color.RED
        return x

        x = node.left
        node.left = x.right
        x.right = node
        x.color = node.color
        node.color = Color.RED
        return x

        node.flip_color()
        node.left.flip_color()
        node.right.flip_color()
        return node

            if node is Leaf:
                return
            if node.value > value:
                _remove(node.left)
            elif node.value < value:
                _remove(node.right)
            else:
                node.valid = False

        _remove(self.root)

            if node is Leaf:
                return 0

            if node.value > max_:
                return _range(node.left)
            elif node.value < min_:
                return _range(node.right)
            else:
                count = _range(node.left) + _range(node.right)
                if node.valid:
                    count += 1
                return count

        return _range(self.root)

        return str(self.root)


    segments.sort()
    tree = RedBlackBST()
    count = 0
    for seg in segments:
        x, action, y = seg
        if action == Action.SEARCH:
            count += tree.count(*y)
        elif action == Action.ADD:
            tree.add(y)
        elif action == Action.REMOVE:
            tree.remove(y)

    return count


    n = int(input())
    segs = []

    [MASK]

    print(count_intersections(segs))


if __name__ == '__main__':
    run()
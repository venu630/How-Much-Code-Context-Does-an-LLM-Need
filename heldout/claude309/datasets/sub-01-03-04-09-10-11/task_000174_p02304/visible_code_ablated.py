    ADD=1
    SEARCH=2
    REMOVE=3
    BLACK=0
    RED=1
    @staticmethod
        return [Color.RED,Color.BLACK][c.value]
    __slots__= ('value','left','right','color','valid')
        self.value=value
        self.left=Leaf
        self.right=Leaf
        self.color=Color.RED
        self.valid=True
        self.color=Color.flip(self.color)
        return self.color==Color.RED
        return ('('+str(self.left)+', '
                +str(self.value)+', '+str(self.right)+')')
        self.value=None
        self.left=None
        self.right=None
        self.color=None
        self.valid=False
        pass
        return False
        return'Leaf'
Leaf = LeafNode()
        self.root=Leaf
                node=Node(value)
                node.left=_add(node.left)
                node.right=_add(node.right)
                    node.valid=True
            node=self._balance(node)
            return node
        self.root=_add(self.root)
        self.root.color=Color.BLACK
            node=self._rotate_left(node)
            node=self._rotate_right(node)
            node=self._flip_colors(node)
        return node
        x=node.right
        node.right=x.left
        x.left=node
        x.color=node.color
        node.color=Color.RED
        return x
        x=node.left
        node.left=x.right
        x.right=node
        x.color=node.color
        node.color=Color.RED
        return x
        node.flip_color()
        node.left.flip_color()
        node.right.flip_color()
        return node
                return
                _remove(node.left)
                _remove(node.right)
                node.valid=False
        _remove(self.root)
                return 0
                return _range(node.left)
                return _range(node.right)
                count=_range(node.left)+_range(node.right)
                    count+=1
                return count
        return _range(self.root)
        return str(self.root)
    segments.sort()
    tree=RedBlackBST()
    count=0
    for seg in segments:
        x,action,y=seg
            count+=tree.count(*y)
            tree.add(y)
            tree.remove(y)
    return count
    n=int(input())
    segs= []
    [MASK]
    print(count_intersections(segs))
    run()
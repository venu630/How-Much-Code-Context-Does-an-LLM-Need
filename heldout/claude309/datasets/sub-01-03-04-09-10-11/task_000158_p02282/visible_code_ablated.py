    none=0
    right=1
    left=-1
        d=1if self.right else 0
        d+=1if self.left else 0
        return self.depth>0and d==0
        d=1if self.right else 0
        d+=1if self.left else 0
        return d
        self.id=id
        self.parent=None
        self.sibling=None
        self.right,self.left=None,None
        self.depth=0
        self.height=0
        self.position=Node.none
        p=self.parent.id if self.parent else-1
        s=self.sibling.id if self.sibling else-1
        d=1if self.right else 0
        d+=1if self.left else 0
        typ='root'
        typ='internal node'
        typ='leaf'
        h=self.height
        return'node {0}: parent = {1}, sibling = {2}, degree = {3}, depth = {4}, height = {5}, {6}'.format(self.id,p,s,d,self.depth,h,typ)
    """?????????????????±???????¨??????????"""
        nd.left.depth=nd.depth+1
        calc_cld_depth(nd.left)
        nd.right.depth=nd.depth+1
        calc_cld_depth(nd.right)
    idx=-1
    proot=None
    for p in preo:
            idx=ino.index(p)
            proot=p
            break
    else:
        raise
    pleft=ino[:idx]
    pright=ino[idx+1:]
    prlen=len(pright)
    pllen=len(pleft)
        pright[0].parent=proot
        pright[0].depth=proot.depth+1
        proot.right=pright[0]
        pleft[0].parent=proot
        pleft[0].depth=proot.depth+1
        proot.left=pleft[0]
        for r in pright:
            r.parent=proot
            r.depth=proot.depth+1
        pprt=rec(preo[1+pllen:],pright)
        proot.right=pprt
        for l in pleft:
            l.parent=proot
            l.depth=proot.depth+1
        pprt=rec(preo[1:1+pllen],pleft)
        proot.left=pprt
    proot.right=None
    proot.left=None
    return proot
n=int(input())
nds = [Node(i+1) for i in range(n)] 
preo= [nds[int(i)-1]for i in input().split()]
ino= [nds[int(i)-1]for i in input().split()]
root = rec(preo, ino)
dq = deque()
visited = [None]*n
cnt = 0
dq.append(root)
[MASK]
ss = ''
for v in visited: ss+=' '+str(v.id)
print(ss[1:])
# ... 








 
def rec(preo, ino):

    # ... 

        proot.right = pprt
    if pllen > 1:
        for l in pleft:
            l.parent = proot
            l.depth = proot.depth + 1
        pprt = rec(preo[1:1+pllen], pleft)
        proot.left = pprt
 

    if prlen == 0: proot.right = None
    if pllen == 0: proot.left = None
    return proot
 

    # ... 

visited = [None]*n
cnt = 0
dq.append(root)
[MASK]

 
ss = ''
for v in visited: ss += ' '+str(v.id)
print(ss[1:])
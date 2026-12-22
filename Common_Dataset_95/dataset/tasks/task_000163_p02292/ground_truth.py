for i in range(0,q):
    s= [int(x) for x in input().split()]
    p2=Point(s[0],s[1])
    
    vector1=p1-p0
    vector2=p2-p0
    if cross(vector1,vector2)>0:
        print('COUNTER_CLOCKWISE')
    
    if cross(vector1,vector2)<0:
        print('CLOCKWISE')
        
    if cross(vector1,vector2)==0:
        if dot(vector1,vector2)<0:
            print('ONLINE_BACK')     
        elif dot(vector1,vector2)>=0 and length(vector1)>=length(vector2) : 
            print('ON_SEGMENT')
        elif dot(vector1,vector2)>0 and length(vector1)<length(vector2) : 
            print('ONLINE_FRONT')

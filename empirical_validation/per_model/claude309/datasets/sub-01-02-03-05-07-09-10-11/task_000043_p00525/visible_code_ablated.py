        self.pad=2**math.ceil(math.log(n,2))
        self.bit= [0]*self.pad*2
        i+=self.pad
            self.bit[i]+=v
            i>>=1
        self.__add(i,-1)
        self.__add(i,1)
        l+=self.pad
        r+=self.pad
        ret=0
            if r & 1:
                r-=1
                ret+=self.bit[r]
            if l & 1:
                ret+=self.bit[l]
                l+=1
            l>>=1
            r>>=1
         
        l=self.pad
        r+=self.pad
        [MASK]
         
        self.pad=2**math.ceil(math.log(n,2))
        self.delay= [0]*self.pad*2
        self.dat= [-1]* (n+1)
        l+=self.pad
        r+=self.pad
            if r & 1:
                r-=1
                self.delay[r]=1
            if l & 1:
                self.delay[l]=1
                l+=1
            l>>=1
            r>>=1
        self.__force(i)
        self.dat[i]=v
        self.__force(i)
            i=self.dat[i]
         
        s1=self.find(a)
        s2=self.find(b)
        if s1 != s2:
            if self.dat[s1] >= self.dat[s2]:
                self.dat[s1]+=self.dat[s2]
                self.dat[s2]=s1
            else:
                self.dat[s2]+=self.dat[s1]
                self.dat[s1]=s2
             
         
        i+=self.pad
            if self.delay[i]:
                 
            i>>=1
         
        if not self.__is_marked(i):
            
        self.dat[i]=-1
        i+=self.pad
            if self.delay[i >> j]:
                self.delay[i>>j]=0
                self.delay[(i>>j)*2]=self.delay[(i>>j)*2+1]=1
        self.delay[i]=0
f.readline()

    l,r=0,len(a)-1
        m= (l+r)//2
        if a[m] < v:
            l=m+1
        else:
            r=m
     
    a=bisect(x_set,a)
    c=bisect(x_set,c)
    if a == c:
        action.append((VERTICAL_LINE_TOP,a,b,-1))
        action.append((VERTICAL_LINE_BOTTOM,a,d,-1))
    else:
        action.append((HORIZONTAL_LINE,a,b,c))
action.sort(key=itemgetter(2,0))
    if action_type == VERTICAL_LINE_TOP:
        vertical_line.add(x1)
        left_line=vertical_line.lower_bound(x1)
        segment_no.union(left_line,x1)
    elif action_type == HORIZONTAL_LINE:
        count=vertical_line.crossing(x1,x2+1)
        if count < 2:
            
        ret+=count-1
        segment_no.mark_delay(x1,x2)
    else:
        left_line=vertical_line.lower_bound(x1)
        if segment_no.union(left_line,x1):
            ret-=1
        vertical_line.delete(x1)
print(ret - 1)
# http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=ALDS1_3_C&lang=jp
import sys
input = sys.stdin.readline

# ... 



    
    def insert(self, x):
        self.N += 1
        if self.head is None:
            self.head = LinkedListElement(x)
            self.head.next = self.head
            self.head.prev = self.head
            return
        newelm = LinkedListElement(x)
        former_tail = self.head.prev
        former_head = self.head

        former_tail.next = newelm
        former_head.prev = newelm
        
        newelm.next = former_head
        newelm.prev = former_tail
        self.head = newelm


        

    def deleteLast(self):
        if self.head is None:
            return
        self.N -= 1
        if self.head is self.head.next:
            self.head = None
            return
        
        former_last = self.head.prev
        former_second_last = self.head.prev.prev
        self.head.prev = former_second_last
        former_second_last.next = self.head

# ... 


    
    def delete(self, x):

    # ... 





    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None


[MASK]
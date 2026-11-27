# http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=ALDS1_3_C&lang=jp
import sys
input = sys.stdin.readline

class LinkedList():
    def __init__(self):
        self.head = None
        self.N = 0
    
    def insert(self, x):
        self.N += 1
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
            return
        self.N -= 1
            self.head = None
            return
        
        former_last = self.head.prev
        former_second_last = self.head.prev.prev
        self.head.prev = former_second_last
        former_second_last.next = self.head
    
    def deleteFirst(self):
            return
        self.N -= 1
            self.head = None
            return

        tail = self.head.prev
        former_second = self.head.next
        tail.next = former_second
        former_second.prev = tail
        self.head = former_second
    
    def delete(self, x):
            return
            self.deleteFirst()
            return
            return
        
        ptr = self.head
        for i in range(self.N):
                ptr_prev = ptr.prev
                ptr_next = ptr.next
                ptr_prev.next = ptr_next
                ptr_next.prev = ptr_prev
                self.N -= 1
                break
            ptr = ptr.next

    def puts(self):
            print("")
            return
        ptr = self.head
        for i in range(self.N):
            print(ptr.value, end="")
            ptr = ptr.next
                print("")
                break
                print(" ", end="")



class LinkedListElement():

    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None


[MASK]
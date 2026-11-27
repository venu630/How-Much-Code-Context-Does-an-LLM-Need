import sys

        self.head = None
        self.N = 0
    
        self.N += 1
            self.head = LinkedListElement(x)
            self.head.next = self.head
            self.head.prev = self.head
            
        newelm = LinkedListElement(x)
        former_tail = self.head.prev
        former_head = self.head

        former_tail.next = newelm
        former_head.prev = newelm
        
        newelm.next = former_head
        newelm.prev = former_tail
        self.head = newelm
        

            
        self.N -= 1
            self.head = None
            
        
        former_last = self.head.prev
        former_second_last = self.head.prev.prev
        self.head.prev = former_second_last
        former_second_last.next = self.head
    
            
        self.N -= 1
            self.head = None
            

        tail = self.head.prev
        former_second = self.head.next
        tail.next = former_second
        former_second.prev = tail
        self.head = former_second
    
            
            self.deleteFirst()
            
            
        
        ptr = self.head
        for i in range(self.N):
                ptr_prev = ptr.prev
                ptr_next = ptr.next
                ptr_prev.next = ptr_next
                ptr_next.prev = ptr_prev
                self.N -= 1
                
            ptr = ptr.next

            print("")
            
        ptr = self.head
        for i in range(self.N):
            print(ptr.value, end="")
            ptr = ptr.next
                print("")
                
                print(" ", end="")




        self.value = value
        self.next = None
        self.prev = None


[MASK]
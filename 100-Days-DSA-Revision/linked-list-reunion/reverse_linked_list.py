class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def create_nodes(self):
            first = Node(10)
            second = Node(20)
            third = Node(30)
            fourth = Node(40)
            fifth = Node(50)
    
            first.next = second
            second.next = third
            third.next = fourth
            fourth.next = fifth
    
            self.head = first

    def reverse(self):
        if self.head is None:
            print("Linked list is empty")
            return

        if self.head.next is None:
            return 

        curr = self.head
        prev = None
        while curr is not None:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        self.head = prev
        
    def display(self):
            if self.head is None:
                print("Linked list is empty")
                return
    
            ptr = self.head
            while ptr:
                print(ptr.data,end=" -> ")
                ptr = ptr.next
            print(None)

ll = LinkedList()

ll.create_nodes()
ll.display()

ll.reverse()
ll.display()
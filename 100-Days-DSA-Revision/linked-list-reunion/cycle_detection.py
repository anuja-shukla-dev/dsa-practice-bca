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
                fifth.next = third

                self.head = first

    def has_cycle(self):
        if self.head is None:
            return False

        slow = self.head
        fast = self.head

        while fast and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True

        return False


ll = LinkedList()
ll.create_nodes()
print(ll.has_cycle())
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

    def display(self):
        temp = self.head

        while temp:
            print(temp.data,end="->")
            temp = temp.next
        print(None)

    def search_element(self, n):
        temp = self.head

        while temp:
            if temp.data == n:
                return f"{n} was found in list"

            temp = temp.next

        return f"{n} was not found in list"

ll = LinkedList()
ll.create_nodes()
ll.display()

print(ll.search_element(30))
print(ll.search_element(60))
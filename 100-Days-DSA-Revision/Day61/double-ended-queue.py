from collections import deque

class Deque:
    def __init__(self, n):
        self.n = n
        self.queue = deque()

    def insert_front(self, value):
        if len(self.queue) >= self.n:
            print("Queue overflow")
            return

        self.queue.appendleft(value)
        print(value,"added at front")

    def insert_rear(self, value):
        if len(self.queue) >= self.n:
            print("Queue overflow")
            return

        self.queue.append(value)
        print(value,"added at rear")

    def delete_front(self):
        if not self.queue:
            print("Queue underflow")
            return

        value = self.queue.popleft()
        print(value,"deleted from front")

    def delete_rear(self):
        if not self.queue:
            print("Queue underflow")
            return

        value = self.queue.pop()
        print(value,"deleted from rear")


    def display(self):
        if not self.queue:
            print("Queue underflow")
            return

        for x in self.queue:
            print(x,end=" ")

def main():
    n = int(input("Enter size of queue: "))
    dq = Deque(n)
    while True:
        choice = int(input("""
                1- Insert at front
                2- Insert at rear
                3- Delete at front
                4- Delete at rear
                5- Display
                6- Exit
                Enter your choice:
                """))
        match choice:
            case 1:
                x = int(input("Enter value: "))
                dq.insert_front(x)

            case 2:
                x = int(input("Enter value: "))
                dq.insert_rear(x)

            case 3:
                dq.delete_front()

            case 4:
                dq.delete_rear()

            case 5:
                dq.display()

            case 6:
                print("Exit")
                break

            case _:
                print("Please enter a valid number")

if __name__ == "__main__":
    main()
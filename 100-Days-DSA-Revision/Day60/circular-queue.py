class CircularQueue:
    def __init__(self, n):
        self.n = n
        self.queue = [None] * n
        self.front = -1
        self.rear = -1

    def enqueue(self, value):
        if self.front == (self.rear + 1) % self.n:
            print("Queue overflow")
            return
        
        elif self.front == -1:
            self.front = self.rear = 0

        else:
            self.rear = (self.rear + 1) % self.n

        self.queue[self.rear] = value

    def dequeue(self):
        if self.front == -1:
            print("Queue underflow")
            return

        elif self.front == self.rear:
            self.front = self.rear = -1

        else:
            self.front = (self.front + 1) % self.n


    def peek(self):
        if self.front == -1:
            print("Queue underflow")

        else:
            print(self.queue[self.front])

    def is_empty(self):
        return self.front == -1
    
    def is_full(self):
        return self.front == (self.rear + 1) % self.n

    def display(self):
        if self.front == -1:
            print("Queue is empty")
            return

        i = self.front

        while True:
            print(self.queue[i],end=" ")

            if i == self.rear:
                break

            i = (i + 1) % self.n

        print()

def main():
    n = int(input("Enter queue size: "))
    cq = CircularQueue(n)

    try:
        while True:
            choice = int(input("""
                1- Enqueue
                2- Dequeue
                3- Peek
                4- Is empty
                5- Is full
                6- Display
                7- Exit
                Enter your choice:
                """))

            match choice:
                case 1:
                    x = int(input("Enter element to insert: "))
                    cq.enqueue(x)

                case 2:
                    cq.dequeue()

                case 3:
                    cq.peek()

                case 4:
                    if cq.is_empty():
                        print("Queue is empty")
                    else:
                        print("Queue is not empty")

                case 5:
                    if cq.is_full():
                        print("Queue is full")
                    else:
                        print("Queue is not full")

                case 6:
                    cq.display()

                case 7:
                    print("Exit")
                    break

                case _:
                    print("Invalid choice")

    except ValueError:
        print("Please enter a valid number: ")
              

if __name__ == "__main__":
    main()
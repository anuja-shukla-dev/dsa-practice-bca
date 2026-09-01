from collections import deque

def enqueue(queue, n):
    queue.append(n)

def dequeue(queue):
    if not queue:
        print("Queue is empty")
    else:
        popped = queue.popleft()
        print("Removed",popped)

def peek(queue):
    if not queue:
        print("Queue is empty")
    else:
        print(queue[0])

def is_empty(queue):
    if not queue:
        print("Queue is empty")
    else:
        print("Queue is not empty")

def display(queue):
    if not queue:
        print("Queue is empty")
    else:
        for x in queue:
            print(x,end=" ")

def main():
    queue = deque()
    
    while True:
        choice = int(input("""
        QUEUE OPERATIONS
        =================
        1- Enqueue
        2- Dequeue
        3- Peek
        4- Is empty
        5- Display
        6- Exit
        Enter your choice: """))
        match choice:
            case 1:
                n = int(input("Enter a number to add: "))
                enqueue(queue, n)

            case 2:
                dequeue(queue)

            case 3:
                peek(queue)

            case 4:
                is_empty(queue)

            case 5:
                display(queue)

            case 6:
                print("Exit")
                break

            case _:
                print("Invalid choice")
                
main()
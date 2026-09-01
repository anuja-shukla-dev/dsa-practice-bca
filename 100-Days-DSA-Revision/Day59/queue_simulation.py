from collections import deque

queue = deque()

def enqueue(queue, n):
    queue.append(n)
    print(n,"added to the queue")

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

enqueue(queue,10)
enqueue(queue,20)
enqueue(queue,30)
dequeue(queue)
enqueue(queue, 40)
peek(queue)
dequeue(queue)
enqueue(queue,50)

for x in queue:
    print(x,end=" ")
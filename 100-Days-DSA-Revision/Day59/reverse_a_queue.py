from collections import deque

queue = deque([10, 20, 30, 40, 50])

reversed_queue = deque()

while len(queue) != 0:
    reversed_item = queue.pop()
    reversed_queue.append(reversed_item)

print("Reverse queue",reversed_queue,end=" ")


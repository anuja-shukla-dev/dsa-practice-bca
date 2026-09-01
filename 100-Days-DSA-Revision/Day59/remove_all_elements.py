from collections import deque

queue = deque([10, 20, 30, 40, 50])

while queue:
    popped = queue.popleft()
    print("Removed",popped)
else:
    print("Queue is empty")

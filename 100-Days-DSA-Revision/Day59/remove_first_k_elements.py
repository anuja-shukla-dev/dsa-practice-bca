from collections import deque

queue = deque([10, 20, 30, 40, 50])

k = 3

for x in range(1, k+1):
    popped = queue.popleft()
    print("Removed",popped)

for i in queue:
    print(i,end=" ")
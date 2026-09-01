from collections import deque

queue = deque([10, 20, 30, 40, 50])

count = 0

for _ in queue:
    count += 1

print("Number of elements",count)
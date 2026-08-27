def next_smaller_element(arr):
    nse = [-1]*len(arr)
    stack = []

    for i in range(len(arr)-1, -1, -1):
        while stack and stack[-1] >= arr[i]:
            stack.pop()

        if not stack:
            nse[i] = -1
        else:
            nse[i] = stack[-1]

        stack.append(arr[i])

    return nse

arr = [1, 7, 4, 9, 3, 7, 6, 2, 5, 11, 5, 10]
print(next_smaller_element(arr))
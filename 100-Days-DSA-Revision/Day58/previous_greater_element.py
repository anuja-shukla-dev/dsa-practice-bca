def previous_greater_element(arr):
    pge = [-1]*len(arr)
    stack = []

    for i in range(len(arr)):
        while stack and stack[-1] <= arr[i]:
            stack.pop()

        if not stack:
            pge[i] = -1
        else:
            pge[i] = stack[-1]

        stack.append(arr[i])

    return pge

arr = [2, 5, 1, 3, 4, 7, 5, 2, 1, 9, 11, 10, 7]
print(previous_greater_element(arr))
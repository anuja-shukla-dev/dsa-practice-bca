def previous_smaller_element(arr):
    pse = [-1]*len(arr)
    stack = []

    for i in range(len(arr)):
        while stack and stack[-1] >= arr[i]:
            stack.pop()

        if not stack:
            pse[i] = -1
        else:
            pse[i] = stack[-1]

        stack.append(arr[i])

    return pse

arr = [2, 5, 1, 3, 4, 7, 5, 2, 1, 9, 11, 10, 7]
print(previous_smaller_element(arr))
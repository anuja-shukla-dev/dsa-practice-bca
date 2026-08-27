def daily_temperatures(temp):
    warm_days = [0] * len(temp)
    stack = []

    for i in range(len(temp)-1, -1, -1):
        while stack and stack[-1][1] <= temp[i]:
            stack.pop()

        if not stack:
            warm_days[i] = 0
        else:
            warm_days[i] = stack[-1][0] - i

        stack.append((i, temp[i]))

    return warm_days


temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
print(daily_temperatures(temperatures))
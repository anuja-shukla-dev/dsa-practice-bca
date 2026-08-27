def stock_span(prices):
    spans = [1]*len(prices)
    stack = []

    for i in range(len(prices)):
        while stack and stack[-1][1] <= prices[i]:
            stack.pop()

        if not stack:
            spans[i] = i + 1
        else:
            spans[i] = i - stack[-1][0]

        stack.append((i, prices[i]))
        
    return spans

prices = [100, 80, 60, 70, 60, 75, 85]
print(stock_span(prices))
def match_paranthesis(stack):
    paranthesis = [ ]
    for i in range(len(stack)):
        if stack[i] == "[" or stack[i] == "{" or stack[i] == "(":
            paranthesis.append(stack[i])
        else:
            if not paranthesis:
                return False

            ch = paranthesis.pop()


            if (stack[i] == "]" and ch == "[") or (stack[i] == "}" and ch == "{") or (stack[i] == ")" and ch == "("):
                continue

            else:
                return False

    return len(paranthesis) == 0


stack = "[({})]"
print(match_paranthesis(stack))



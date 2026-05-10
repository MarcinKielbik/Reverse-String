def reverse(s: list[str]):
    stack = []

    for c in s:
        stack.append(c)

    i = 0
    while stack:
        s[i] = stack.pop()
        i += 1

    return s

st = ['h', 'e', 'l', 'l', 'o']

print(reverse(st))
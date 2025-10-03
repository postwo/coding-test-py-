T = int(input())

for _ in range(T):
    ps = input().strip()
    stack = []
    is_vps = True

    for char in ps:
        if char == '(':
            stack.append(char)
        else:  # char == ')'
            if not stack:
                is_vps = False
                break
            stack.pop()

    if is_vps and not stack:
        print("YES")
    else:
        print("NO")

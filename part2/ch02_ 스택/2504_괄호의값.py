s = input().strip()
stack = []

for ch in s:
    if ch == '(' or ch == '[':
        stack.append(ch)
    elif ch == ')':
        temp = 0
        while stack:
            top = stack.pop()
            if top == '(':
                stack.append(2 if temp == 0 else 2*temp)
                break
            elif isinstance(top, int):
                temp += top
            else:
                # 올바르지 않은 괄호
                print(0)
                exit(0)
        else:
            # 매칭할 '('가 없음
            print(0)
            exit(0)
    elif ch == ']':
        temp = 0
        while stack:
            top = stack.pop()
            if top == '[':
                stack.append(3 if temp == 0 else 3*temp)
                break
            elif isinstance(top, int):
                temp += top
            else:
                # 올바르지 않은 괄호
                print(0)
                exit(0)
        else:
            # 매칭할 '['가 없음
            print(0)
            exit(0)
    else:
        # 괄호 외의 문자
        print(0)
        exit(0)

# 최종 스택에 숫자만 남아 있어야 함
result = 0
for item in stack:
    if isinstance(item, int):
        result += item
    else:
        print(0)
        exit(0)

print(result)

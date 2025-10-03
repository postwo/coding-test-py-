import sys

input = sys.stdin.readline

N = int(input())
expression = input().strip()
values = [int(input()) for _ in range(N)]

stack = []

for ch in expression:
    if 'A' <= ch <= 'Z':
        stack.append(values[ord(ch) - ord('A')])
    else:
        b = stack.pop()
        a = stack.pop()
        if ch == '+':
            stack.append(a + b)
        elif ch == '-':
            stack.append(a - b)
        elif ch == '*':
            stack.append(a * b)
        elif ch == '/':
            stack.append(a / b)  # 소수 계산 가능

print(f"{stack[0]:.2f}")

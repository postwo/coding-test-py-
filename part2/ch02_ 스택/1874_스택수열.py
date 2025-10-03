import sys
input = sys.stdin.readline

n = int(input())
sequence = [int(input()) for _ in range(n)]

stack = []
result = []
current = 1  # 1부터 n까지 push

possible = True

for num in sequence:
    # num이 current보다 크거나 같으면 push
    while current <= num:
        stack.append(current)
        result.append('+')
        current += 1
    # 스택 top이 목표 숫자면 pop
    if stack[-1] == num:
        stack.pop()
        result.append('-')
    else:
        possible = False
        break

if not possible:
    print("NO")
else:
    print("\n".join(result))

import sys
input = sys.stdin.readline

N, P = map(int, input().split())
stacks = [[] for _ in range(7)]  # 1번 줄~6번 줄

count = 0

for _ in range(N):
    line, fret = map(int, input().split())
    stack = stacks[line]

    # 현재 누른 프렛이 더 크면 pop
    while stack and stack[-1] > fret:
        stack.pop()
        count += 1

    # 스택이 비어있거나 top이 현재 프렛보다 작으면 push
    if not stack or stack[-1] < fret:
        stack.append(fret)
        count += 1
    # stack[-1] == fret → 아무 동작 없음

print(count)

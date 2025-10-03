import sys
input = sys.stdin.readline

N = int(input())
buildings = [int(input()) for _ in range(N)]

stack = []
total = 0

for h in buildings:
    count = 0
    while stack and stack[-1] <= h:
        stack.pop()
        count += 1
    if stack:
        count += 1
    total += count
    stack.append(h)

print(total)

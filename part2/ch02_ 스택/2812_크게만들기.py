import sys
input = sys.stdin.readline

N, K = map(int, input().split())
number = input().strip()

stack = []

remove_count = 0

for num in number:
    while stack and remove_count < K and stack[-1] < num:
        stack.pop()
        remove_count += 1
    stack.append(num)

# 아직 K개를 제거하지 못했으면 뒤에서 제거
while remove_count < K:
    stack.pop()
    remove_count += 1

print("".join(stack))

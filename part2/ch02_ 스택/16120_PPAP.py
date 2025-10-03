import sys

s = sys.stdin.readline().strip()
stack = []

for ch in s:
    stack.append(ch)
    # 스택 마지막 4개가 "PPAP"이면 "P"로 치환
    if len(stack) >= 4 and "".join(stack[-4:]) == "PPAP":
        for _ in range(4):
            stack.pop()
        stack.append("P")

# 마지막에 "P" 하나만 남아 있어야 함
if stack == ["P"]:
    print("PPAP")
else:
    print("NP")

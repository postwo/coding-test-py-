import sys

s = sys.stdin.readline().rstrip()
stack = []
result = []
tag = False

for ch in s:
    if ch == '<':
        # 태그 시작, 스택 비우기
        while stack:
            result.append(stack.pop())
        tag = True
        result.append(ch)
    elif ch == '>':
        tag = False
        result.append(ch)
    elif tag:
        # 태그 안이면 그대로
        result.append(ch)
    elif ch == ' ':
        # 공백이면 단어 뒤집어서 추가 후 공백 추가
        while stack:
            result.append(stack.pop())
        result.append(' ')
    else:
        # 단어이면 스택에 쌓기
        stack.append(ch)

# 마지막 단어 남아있으면 뒤집어서 추가
while stack:
    result.append(stack.pop())

print("".join(result))

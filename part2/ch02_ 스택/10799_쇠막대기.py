import sys

s = sys.stdin.readline().strip()
stack = []
result = 0

for i in range(len(s)):
    if s[i] == '(':
        stack.append('(')
    else:  # ')'
        stack.pop()
        if s[i-1] == '(':   # 직전이 '(' → 레이저
            result += len(stack)   # 현재 열려 있는 쇠막대기 수만큼 잘림
        else:               # 쇠막대기 끝
            result += 1

print(result)

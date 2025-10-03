import sys
input = sys.stdin.readline

T = int(input())

for _ in range(T):
    keystrokes = input().rstrip()
    left = []
    right = []

    for char in keystrokes:
        if char == '<':
            if left:
                right.append(left.pop())
        elif char == '>':
            if right:
                left.append(right.pop())
        elif char == '-':
            if left:
                left.pop()
        else:
            left.append(char)

    # 최종 비밀번호 출력
    print(''.join(left + right[::-1]))
